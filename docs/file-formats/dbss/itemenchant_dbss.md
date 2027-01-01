# `itemenchant.dbss` Format

## Purpose

The per-item enchant table, and in practice the closest thing the client data has
to a master item table. It holds one variable-length block per
(item, enchant level) pair, keyed through a required offset companion. Each block
carries the item's icon path as an inline string, which makes this file the
authoritative item ID to icon mapping, the one thing that cannot be derived from
an item ID alone. Items that place or summon something (furniture, fences,
crops, pets) also name that character, which links them to
`characterobject.dbss` and `characterstatic.dbss`.

At roughly 194 MB it is the largest file in the game data.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes       | Records                                                                                                                                                                                                                                                                                                                                                                                                                        | Row bytes |
| ------ | -------------- | ------------------------ | ----------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------- |
| 58     | 3561 and later | `itemenchant.dbss`       | 206,489,027 | 171,466 Block, 171,466 Item Head, 171,466 Key Part, 171,466 Message Part, 171,466 Price Part, 171,466 Popup Part, 171,466 Character Part, 171,466 Window Part, 171,466 Text Part, 171,466 End Part, 171,466 Item Front, 171,466 Item Limits, 171,466 Class Skill Block, 171,466 Icon Tail, 171,466 Message Tail, 1,044 Jewel Need Item, 114 Popup Result Item, 5,561 Character Entry, 278,643 Class Entry, 2,944 Servant Entry | 5         |
| 58     | 3561 and later | `itemenchantoffset.dbss` | 2,057,168   | 171,429 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 57     | 3435 to 3537   | `itemenchant.dbss`       | 203,841,137 | 170,053 Item Front, 170,053 Item Limits, 277,513 Class Entry, 170,053 Class Skill Block, 170,053 Item Head, 170,053 Key Part, 170,053 Icon Tail, 170,053 Message Part, 170,053 Message Tail, 170,053 Price Part, 170,053 Popup Part, 170,053 Character Part, 170,053 Window Part, 170,053 Text Part, 170,053 End Part, 170,053 Block, 5,556 Character Entry, 2,852 Servant Entry, 114 Popup Result Item, 1,044 Jewel Need Item | 5         |
| 57     | 3435 to 3537   | `itemenchantoffset.dbss` | 2,040,656   | 170,053 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 56     | 3426           | `itemenchant.dbss`       | 203,589,849 | 169,255 Item Front, 169,255 Item Limits, 293,909 Class Entry, 169,255 Class Skill Block, 169,255 Item Head, 169,255 Key Part, 169,255 Icon Tail, 169,255 Message Part, 169,255 Message Tail, 169,255 Price Part, 169,255 Popup Part, 169,255 Character Part, 169,255 Window Part, 169,255 Text Part, 169,255 End Part, 169,255 Block, 5,544 Character Entry, 2,852 Servant Entry, 114 Popup Result Item, 1,052 Jewel Need Item | 5         |
| 56     | 3426           | `itemenchantoffset.dbss` | 2,031,080   | 169,255 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 55     | 3412 to 3418   | `itemenchant.dbss`       | 202,212,793 | 168,860 Item Front, 168,860 Item Limits, 293,814 Class Entry, 168,860 Class Skill Block, 168,860 Item Head, 168,860 Key Part, 168,860 Icon Tail, 168,860 Message Part, 168,860 Message Tail, 168,860 Price Part, 168,860 Popup Part, 168,860 Character Part, 168,860 Window Part, 168,860 Text Part, 168,860 End Part, 168,860 Block, 5,544 Character Entry, 2,852 Servant Entry, 114 Popup Result Item, 1,052 Jewel Need Item | 5         |
| 55     | 3412 to 3418   | `itemenchantoffset.dbss` | 2,026,340   | 168,860 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 54     | 3402           | `itemenchant.dbss`       | 201,236,895 | 168,183 Item Front, 168,183 Item Limits, 293,410 Class Entry, 168,183 Class Skill Block, 168,183 Item Head, 168,183 Key Part, 168,183 Icon Tail, 168,183 Message Part, 168,183 Message Tail, 168,183 Price Part, 168,183 Popup Part, 168,183 Character Part, 168,183 Window Part, 168,183 Text Part, 168,183 End Part, 168,183 Block, 5,524 Character Entry, 2,848 Servant Entry, 114 Popup Result Item, 1,042 Jewel Need Item | 5         |
| 54     | 3402           | `itemenchantoffset.dbss` | 2,018,216   | 168,183 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 53     | 3396           | `itemenchant.dbss`       | 201,165,160 | 168,121 Item Front, 168,121 Item Limits, 293,377 Class Entry, 168,121 Class Skill Block, 168,121 Item Head, 168,121 Key Part, 168,121 Icon Tail, 168,121 Message Part, 168,121 Message Tail, 168,121 Price Part, 168,121 Popup Part, 168,121 Character Part, 168,121 Window Part, 168,121 Text Part, 168,121 End Part, 168,121 Block, 5,523 Character Entry, 2,848 Servant Entry, 114 Popup Result Item, 1,042 Jewel Need Item | 5         |
| 53     | 3396           | `itemenchantoffset.dbss` | 2,017,472   | 168,121 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 52     | 3387           | `itemenchant.dbss`       | 198,739,580 | 166,027 Item Front, 166,027 Item Limits, 285,786 Class Entry, 166,027 Class Skill Block, 166,027 Item Head, 166,027 Key Part, 166,027 Icon Tail, 166,027 Message Part, 166,027 Message Tail, 166,027 Price Part, 166,027 Popup Part, 166,027 Character Part, 166,027 Window Part, 166,027 Text Part, 166,027 End Part, 166,027 Block, 5,521 Character Entry, 2,848 Servant Entry, 114 Popup Result Item, 1,042 Jewel Need Item | 5         |
| 52     | 3387           | `itemenchantoffset.dbss` | 1,992,344   | 166,027 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 51     | 3381           | `itemenchant.dbss`       | 198,142,840 | 166,018 Item Front, 166,018 Item Limits, 285,786 Class Entry, 166,018 Class Skill Block, 166,018 Item Head, 166,018 Key Part, 166,018 Icon Tail, 166,018 Message Part, 166,018 Message Tail, 166,018 Price Part, 166,018 Popup Part, 166,018 Character Part, 166,018 Window Part, 166,018 Text Part, 166,018 End Part, 166,018 Block, 5,521 Character Entry, 2,848 Servant Entry, 114 Popup Result Item, 1,042 Jewel Need Item | 3         |
| 51     | 3381           | `itemenchantoffset.dbss` | 1,992,236   | 166,018 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 50     | 3203 to 3373   | `itemenchant.dbss`       | 195,874,942 | 165,788 Item Front, 165,788 Item Limits, 285,631 Class Entry, 165,788 Class Skill Block, 165,788 Item Head, 165,788 Key Part, 165,788 Icon Tail, 165,788 Message Part, 165,788 Message Tail, 165,788 Price Part, 165,788 Popup Part, 165,788 Character Part, 165,788 Window Part, 165,788 Text Part, 165,788 End Part, 165,788 Block, 5,521 Character Entry, 2,848 Servant Entry, 114 Popup Result Item, 1,042 Jewel Need Item | 3         |
| 50     | 3203 to 3373   | `itemenchantoffset.dbss` | 1,989,476   | 165,788 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 49     | 3177 to 3193   | `itemenchant.dbss`       | 195,328,834 | 166,423 Item Front, 166,423 Item Limits, 287,145 Class Entry, 166,423 Class Skill Block, 166,423 Item Head, 166,423 Key Part, 166,423 Icon Tail, 166,423 Message Part, 166,423 Message Tail, 166,423 Price Part, 166,423 Popup Part, 166,423 Character Part, 166,423 Window Part, 166,423 Text Part, 166,423 End Part, 166,423 Block, 4,999 Character Entry, 2,847 Servant Entry, 114 Popup Result Item, 1,048 Jewel Need Item | 3         |
| 49     | 3177 to 3193   | `itemenchantoffset.dbss` | 1,997,096   | 166,423 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 48     | 3037 to 3169   | `itemenchant.dbss`       | 195,980,625 | 166,340 Item Front, 166,340 Item Limits, 286,943 Class Entry, 166,340 Class Skill Block, 166,340 Item Head, 166,340 Key Part, 166,340 Icon Tail, 166,340 Message Part, 166,340 Message Tail, 166,340 Price Part, 166,340 Popup Part, 166,340 Character Part, 166,340 Window Part, 166,340 Text Part, 166,340 End Part, 166,340 Block, 5,001 Character Entry, 3,051 Servant Entry, 114 Popup Result Item, 1,044 Jewel Need Item | 3         |
| 48     | 3037 to 3169   | `itemenchantoffset.dbss` | 1,996,100   | 166,340 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 47     | 2900 to 3030   | `itemenchant.dbss`       | 194,249,082 | 163,656 Item Front, 163,656 Item Limits, 284,342 Class Entry, 163,656 Class Skill Block, 163,656 Item Head, 163,656 Key Part, 163,656 Icon Tail, 163,656 Message Part, 163,656 Message Tail, 163,656 Price Part, 163,656 Popup Part, 163,656 Character Part, 163,656 Window Part, 163,656 Text Part, 163,656 End Part, 163,656 Block, 5,006 Character Entry, 3,051 Servant Entry, 114 Popup Result Item, 1,040 Jewel Need Item | 3         |
| 47     | 2900 to 3030   | `itemenchantoffset.dbss` | 1,963,892   | 163,656 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 46     | 2601 to 2891   | `itemenchant.dbss`       | 186,021,158 | 156,734 Item Front, 156,734 Item Limits, 271,344 Class Entry, 156,734 Class Skill Block, 156,734 Item Head, 156,734 Key Part, 156,734 Icon Tail, 156,734 Message Part, 156,734 Message Tail, 156,734 Price Part, 156,734 Popup Part, 156,734 Character Part, 156,734 Window Part, 156,734 Text Part, 156,734 End Part, 156,734 Block, 4,855 Character Entry, 3,050 Servant Entry, 114 Popup Result Item, 1,080 Jewel Need Item | 3         |
| 46     | 2601 to 2891   | `itemenchantoffset.dbss` | 1,880,828   | 156,734 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 45     | 2498 to 2592   | `itemenchant.dbss`       | 170,872,515 | 146,228 Item Front, 146,228 Item Limits, 263,532 Class Entry, 146,228 Class Skill Block, 146,228 Item Head, 146,228 Key Part, 146,228 Icon Tail, 146,228 Message Part, 146,228 Message Tail, 146,228 Price Part, 146,228 Popup Part, 146,228 Character Part, 146,228 Window Part, 146,228 Text Part, 146,228 End Part, 146,228 Block, 4,792 Character Entry, 3,045 Servant Entry, 1,038 Jewel Need Item, 12 Popup Result Item  | 3         |
| 45     | 2498 to 2592   | `itemenchantoffset.dbss` | 1,754,756   | 146,228 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 44     | 2444 to 2492   | `itemenchant.dbss`       | 164,829,361 | 141,425 Item Front, 141,425 Item Limits, 253,665 Class Entry, 141,425 Class Skill Block, 141,425 Item Head, 141,425 Key Part, 141,425 Icon Tail, 141,425 Message Part, 141,425 Message Tail, 141,425 Price Part, 141,425 Popup Part, 141,425 Character Part, 141,425 Window Part, 141,425 Text Part, 141,425 End Part, 141,425 Block, 3,045 Servant Entry, 4,876 Character Entry, 1,039 Jewel Need Item, 12 Popup Result Item  | 3         |
| 44     | 2444 to 2492   | `itemenchantoffset.dbss` | 1,697,120   | 141,425 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 43     | 2302 to 2438   | `itemenchant.dbss`       | 162,980,916 | 140,975 Item Front, 140,975 Item Limits, 253,365 Class Entry, 140,975 Class Skill Block, 140,975 Item Head, 140,975 Key Part, 140,975 Icon Tail, 140,975 Message Part, 140,975 Message Tail, 140,975 Price Part, 140,975 Popup Part, 140,975 Character Part, 140,975 Window Part, 140,975 Text Part, 140,975 End Part, 140,975 Block, 3,045 Servant Entry, 4,875 Character Entry, 1,039 Jewel Need Item, 12 Popup Result Item  | 3         |
| 43     | 2302 to 2438   | `itemenchantoffset.dbss` | 1,691,720   | 140,975 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 42     | 2259 to 2295   | `itemenchant.dbss`       | 149,892,238 | 131,322 Item Front, 131,322 Item Limits, 238,512 Class Entry, 131,322 Class Skill Block, 131,322 Item Head, 131,322 Key Part, 131,322 Icon Tail, 131,322 Message Part, 131,322 Message Tail, 131,322 Price Part, 131,322 Popup Part, 131,322 Character Part, 131,322 Window Part, 131,322 Text Part, 131,322 End Part, 131,322 Block, 3,037 Servant Entry, 4,766 Character Entry, 1,041 Jewel Need Item, 12 Popup Result Item  | 3         |
| 42     | 2259 to 2295   | `itemenchantoffset.dbss` | 1,575,884   | 131,322 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 41     | 2218 to 2250   | `itemenchant.dbss`       | 150,295,481 | 130,883 Item Front, 130,883 Item Limits, 238,358 Class Entry, 130,883 Class Skill Block, 130,883 Item Head, 130,883 Key Part, 130,883 Icon Tail, 130,883 Message Part, 130,883 Message Tail, 130,883 Price Part, 130,883 Popup Part, 130,883 Character Part, 130,883 Window Part, 130,883 Text Part, 130,883 End Part, 130,883 Block, 3,037 Servant Entry, 4,761 Character Entry, 1,039 Jewel Need Item, 12 Popup Result Item  | 3         |
| 41     | 2218 to 2250   | `itemenchantoffset.dbss` | 1,570,616   | 130,883 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 40     | 2196 to 2215   | `itemenchant.dbss`       | 146,389,306 | 127,907 Item Front, 127,907 Item Limits, 236,140 Class Entry, 127,907 Class Skill Block, 127,907 Item Head, 127,907 Key Part, 127,907 Icon Tail, 127,907 Message Part, 127,907 Message Tail, 127,907 Price Part, 127,907 Popup Part, 127,907 Character Part, 127,907 Window Part, 127,907 Text Part, 127,907 End Part, 127,907 Block, 3,037 Servant Entry, 4,531 Character Entry, 971 Jewel Need Item, 12 Popup Result Item    | 3         |
| 40     | 2196 to 2215   | `itemenchantoffset.dbss` | 1,534,904   | 127,907 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 39     | 2189 to 2192   | `itemenchant.dbss`       | 278,057,091 | 126,768 Item Front, 126,768 Item Limits, 126,768 Class Skill Block, 126,768 Item Head, 126,768 Key Part, 126,768 Icon Tail, 126,768 Message Part, 126,768 Message Tail, 126,768 Price Part, 126,768 Popup Part, 126,768 Character Part, 126,768 Window Part, 126,768 Text Part, 126,768 End Part, 126,768 Block, 4,527 Character Entry, 971 Jewel Need Item, 12 Popup Result Item                                              | 81        |
| 39     | 2189 to 2192   | `itemenchantoffset.dbss` | 1,521,236   | 126,768 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 38     | 2151 to 2183   | `itemenchant.dbss`       | 279,128,057 | 126,739 Item Front, 126,739 Item Limits, 126,739 Class Skill Block, 126,739 Item Head, 126,739 Key Part, 126,739 Icon Tail, 126,739 Message Part, 126,739 Message Tail, 126,739 Price Part, 126,739 Popup Part, 126,739 Character Part, 126,739 Window Part, 126,739 Text Part, 126,739 End Part, 126,739 Block, 4,516 Character Entry, 971 Jewel Need Item, 12 Popup Result Item                                              | 81        |
| 38     | 2151 to 2183   | `itemenchantoffset.dbss` | 1,520,888   | 126,739 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 37     | 2142 to 2147   | `itemenchant.dbss`       | 226,686,017 | 126,052 Item Front, 126,052 Item Limits, 126,052 Class Skill Block, 126,052 Item Head, 126,052 Key Part, 126,052 Icon Tail, 126,052 Message Part, 126,052 Message Tail, 126,052 Price Part, 126,052 Popup Part, 126,052 Character Part, 126,052 Window Part, 126,052 Text Part, 126,052 End Part, 126,052 Block, 4,491 Character Entry, 971 Jewel Need Item, 12 Popup Result Item                                              | 81        |
| 37     | 2142 to 2147   | `itemenchantoffset.dbss` | 1,512,644   | 126,052 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 36     | 2107 to 2138   | `itemenchant.dbss`       | 226,462,956 | 126,032 Item Front, 126,032 Item Limits, 126,032 Class Skill Block, 126,032 Item Head, 126,032 Key Part, 126,032 Icon Tail, 126,032 Message Part, 126,032 Message Tail, 126,032 Price Part, 126,032 Popup Part, 126,032 Character Part, 126,032 Window Part, 126,032 Text Part, 126,032 End Part, 126,032 Block, 4,485 Character Entry, 971 Jewel Need Item, 12 Popup Result Item                                              | 81        |
| 36     | 2107 to 2138   | `itemenchantoffset.dbss` | 1,512,404   | 126,032 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 35     | 2089 to 2098   | `itemenchant.dbss`       | 220,350,968 | 122,628 Item Front, 122,628 Item Limits, 122,628 Class Skill Block, 122,628 Item Head, 122,628 Key Part, 122,628 Icon Tail, 122,628 Message Part, 122,628 Message Tail, 122,628 Price Part, 122,628 Popup Part, 122,628 Character Part, 122,628 Window Part, 122,628 Text Part, 122,628 End Part, 122,628 Block, 4,466 Character Entry, 971 Jewel Need Item, 12 Popup Result Item                                              | 81        |
| 35     | 2089 to 2098   | `itemenchantoffset.dbss` | 1,471,556   | 122,628 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 34     | 2073 to 2081   | `itemenchant.dbss`       | 214,842,563 | 119,451 Item Front, 119,451 Item Limits, 119,451 Class Skill Block, 119,451 Item Head, 119,451 Key Part, 119,451 Icon Tail, 119,451 Message Part, 119,451 Message Tail, 119,451 Price Part, 119,451 Popup Part, 119,451 Character Part, 119,451 Window Part, 119,451 Text Part, 119,451 End Part, 119,451 Block, 4,541 Character Entry, 567 Jewel Need Item, 12 Popup Result Item                                              | 81        |
| 34     | 2073 to 2081   | `itemenchantoffset.dbss` | 1,433,432   | 119,451 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 33     | 1996 to 2067   | `itemenchant.dbss`       | 208,301,339 | 116,427 Item Front, 116,427 Item Limits, 116,427 Class Skill Block, 116,427 Item Head, 116,427 Key Part, 116,427 Icon Tail, 116,427 Message Part, 116,427 Message Tail, 116,427 Price Part, 116,427 Popup Part, 116,427 Character Part, 116,427 Window Part, 116,427 Text Part, 116,427 End Part, 116,427 Block, 4,444 Character Entry, 567 Jewel Need Item, 12 Popup Result Item                                              | 81        |
| 33     | 1996 to 2067   | `itemenchantoffset.dbss` | 1,397,144   | 116,427 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 32     | 1933 to 1991   | `itemenchant.dbss`       | 204,310,439 | 114,941 Item Front, 114,941 Item Limits, 114,941 Class Skill Block, 114,941 Item Head, 114,941 Key Part, 114,941 Icon Tail, 114,941 Message Tail, 114,941 Price Part, 114,941 Popup Part, 114,941 Character Part, 114,941 Window Part, 114,941 Text Part, 114,941 End Part, 114,941 Block, 4,392 Character Entry, 567 Jewel Need Item, 12 Popup Result Item                                                                    | 81        |
| 32     | 1933 to 1991   | `itemenchantoffset.dbss` | 1,379,312   | 114,941 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 31     | 1832 to 1927   | `itemenchant.dbss`       | 198,112,683 | 113,130 Item Front, 113,130 Item Limits, 113,130 Class Skill Block, 113,130 Item Head, 113,130 Key Part, 113,130 Icon Tail, 113,130 Message Tail, 113,130 Price Part, 113,130 Popup Part, 113,130 Character Part, 113,130 Window Part, 113,130 Text Part, 113,130 End Part, 113,130 Block, 4,371 Character Entry, 567 Jewel Need Item, 12 Popup Result Item                                                                    | 81        |
| 31     | 1832 to 1927   | `itemenchantoffset.dbss` | 1,357,580   | 113,130 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 30     | 1790 to 1826   | `itemenchant.dbss`       | 177,679,819 | 102,334 Item Front, 102,334 Item Limits, 102,334 Item Head, 102,334 Event Part, 102,334 Market Part, 102,334 Class Skill Block, 102,334 Key Part, 102,334 Tail, 102,334 End Part, 102,334 Block, 4,086 Character Entry, 545 Jewel Need Item                                                                                                                                                                                    | 103       |
| 30     | 1790 to 1826   | `itemenchantoffset.dbss` | 1,228,028   | 102,334 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 29     | 1754 to 1784   | `itemenchant.dbss`       | 171,791,213 | 101,374 Item Front, 101,374 Item Limits, 101,374 Item Head, 101,374 Event Part, 101,374 Market Part, 101,374 Class Skill Block, 101,374 Key Part, 101,374 Tail, 101,374 End Part, 101,374 Block, 4,052 Character Entry, 486 Jewel Need Item                                                                                                                                                                                    | 99        |
| 29     | 1754 to 1784   | `itemenchantoffset.dbss` | 1,216,508   | 101,374 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 28     | 1717 to 1749   | `itemenchant.dbss`       | 171,163,787 | 101,066 Item Front, 101,066 Item Limits, 101,066 Item Head, 101,066 Event Part, 101,066 Market Part, 101,066 Class Skill Block, 101,066 Key Part, 101,066 Tail, 101,066 End Part, 101,066 Block, 4,045 Character Entry, 486 Jewel Need Item                                                                                                                                                                                    | 99        |
| 28     | 1717 to 1749   | `itemenchantoffset.dbss` | 1,212,812   | 101,066 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                             | 12        |
| 27     | 1537 to 1710   | `itemenchant.dbss`       | 126,223,521 | 78,820 Item Front, 78,820 Item Limits, 78,820 Item Head, 78,820 Event Part, 78,820 Market Part, 78,820 Class Skill Block, 78,820 Key Part, 78,820 Tail, 78,820 End Part, 78,820 Block, 4,008 Character Entry, 476 Jewel Need Item                                                                                                                                                                                              | 99        |
| 27     | 1537 to 1710   | `itemenchantoffset.dbss` | 945,860     | 78,820 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 26     | 1481 to 1529   | `itemenchant.dbss`       | 111,942,181 | 70,415 Item Front, 70,415 Item Limits, 70,415 Item Head, 70,415 Event Part, 70,415 Market Part, 70,415 Class Skill Block, 70,415 Key Part, 70,415 Tail, 70,415 End Part, 70,415 Block, 3,820 Character Entry, 452 Jewel Need Item                                                                                                                                                                                              | 99        |
| 26     | 1481 to 1529   | `itemenchantoffset.dbss` | 845,000     | 70,415 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 25     | 1485 to 1493   | `itemenchant.dbss`       | 110,846,918 | 69,696 Item Front, 69,696 Item Limits, 69,696 Item Head, 69,696 Event Part, 69,696 Market Part, 69,696 Class Skill Block, 69,696 Key Part, 69,696 Tail, 69,696 End Part, 69,696 Block, 3,810 Character Entry, 452 Jewel Need Item                                                                                                                                                                                              | 99        |
| 25     | 1485 to 1493   | `itemenchantoffset.dbss` | 836,372     | 69,696 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 24     | 1462 to 1474   | `itemenchant.dbss`       | 107,028,987 | 67,743 Item Front, 67,743 Item Limits, 67,743 Item Head, 67,743 Event Part, 67,743 Market Part, 67,743 Class Skill Block, 67,743 Key Part, 67,743 Tail, 67,743 End Part, 67,743 Block, 3,799 Character Entry, 452 Jewel Need Item                                                                                                                                                                                              | 99        |
| 24     | 1462 to 1474   | `itemenchantoffset.dbss` | 812,936     | 67,743 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 23     | 1450 to 1459   | `itemenchant.dbss`       | 102,288,338 | 64,852 Item Front, 64,852 Item Limits, 64,852 Item Head, 64,852 Event Part, 64,852 Market Part, 64,852 Class Skill Block, 64,852 Key Part, 64,852 Tail, 64,852 End Part, 64,852 Block, 3,790 Character Entry, 452 Jewel Need Item                                                                                                                                                                                              | 99        |
| 23     | 1450 to 1459   | `itemenchantoffset.dbss` | 778,244     | 64,852 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 22     | 1439 to 1445   | `itemenchant.dbss`       | 101,605,297 | 64,498 Item Front, 64,498 Item Limits, 64,498 Item Head, 64,498 Event Part, 64,498 Market Part, 64,498 Class Skill Block, 64,498 Key Part, 64,498 Tail, 64,498 End Part, 64,498 Block, 3,727 Character Entry, 452 Jewel Need Item                                                                                                                                                                                              | 99        |
| 22     | 1439 to 1445   | `itemenchantoffset.dbss` | 773,996     | 64,498 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 21     | 1421 to 1433   | `itemenchant.dbss`       | 100,520,829 | 64,004 Item Front, 64,004 Item Limits, 64,004 Item Head, 64,004 Event Part, 64,004 Market Part, 64,004 Class Skill Block, 64,004 Key Part, 64,004 Tail, 64,004 End Part, 64,004 Block, 3,708 Character Entry, 452 Jewel Need Item                                                                                                                                                                                              | 99        |
| 21     | 1421 to 1433   | `itemenchantoffset.dbss` | 768,068     | 64,004 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 20     | 1327 to 1417   | `itemenchant.dbss`       | 97,202,002  | 62,154 Item Front, 62,154 Item Limits, 62,154 Item Head, 62,154 Event Part, 62,154 Market Part, 62,154 Class Skill Block, 62,154 Key Part, 62,154 Tail, 62,154 End Part, 62,154 Block, 3,612 Character Entry, 448 Jewel Need Item                                                                                                                                                                                              | 99        |
| 20     | 1327 to 1417   | `itemenchantoffset.dbss` | 745,868     | 62,154 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 19     | 1321 to 1324   | `itemenchant.dbss`       | 82,932,259  | 53,539 Item Front, 53,539 Item Limits, 53,539 Item Head, 53,539 Event Part, 53,539 Market Part, 53,539 Class Skill Block, 53,539 Key Part, 53,539 Tail, 53,539 End Part, 53,539 Block, 446 Jewel Need Item, 3,499 Character Entry                                                                                                                                                                                              | 99        |
| 19     | 1321 to 1324   | `itemenchantoffset.dbss` | 642,488     | 53,539 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 18     | 1304 to 1319   | `itemenchant.dbss`       | 82,114,351  | 53,095 Item Front, 53,095 Item Limits, 53,095 Item Head, 53,095 Event Part, 53,095 Market Part, 53,095 Class Skill Block, 53,095 Key Part, 53,095 Tail, 53,095 End Part, 53,095 Block, 446 Jewel Need Item, 3,497 Character Entry                                                                                                                                                                                              | 99        |
| 18     | 1304 to 1319   | `itemenchantoffset.dbss` | 637,160     | 53,095 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 17     | 1292           | `itemenchant.dbss`       | 80,310,842  | 52,008 Item Front, 52,008 Item Limits, 52,008 Item Head, 52,008 Event Part, 52,008 Market Part, 52,008 Class Skill Block, 52,008 Key Part, 52,008 Tail, 52,008 End Part, 52,008 Block, 446 Jewel Need Item, 3,472 Character Entry                                                                                                                                                                                              | 99        |
| 17     | 1292           | `itemenchantoffset.dbss` | 624,116     | 52,008 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 16     | 1276 to 1286   | `itemenchant.dbss`       | 80,197,502  | 51,971 Item Front, 51,971 Item Limits, 51,971 Item Head, 51,971 Event Part, 51,971 Market Part, 51,971 Class Skill Block, 51,971 Key Part, 51,971 Tail, 51,971 End Part, 51,971 Block, 446 Jewel Need Item, 3,395 Character Entry                                                                                                                                                                                              | 99        |
| 16     | 1276 to 1286   | `itemenchantoffset.dbss` | 623,672     | 51,971 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 15     | 1267           | `itemenchant.dbss`       | 79,488,617  | 51,568 Item Front, 51,568 Item Limits, 51,568 Item Head, 51,568 Event Part, 51,568 Market Part, 51,568 Class Skill Block, 51,568 Key Part, 51,568 Tail, 51,568 End Part, 51,568 Block, 444 Jewel Need Item, 3,380 Character Entry                                                                                                                                                                                              | 99        |
| 15     | 1267           | `itemenchantoffset.dbss` | 618,836     | 51,568 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 14     | 1256 to 1261   | `itemenchant.dbss`       | 81,813,786  | 51,574 Item Front, 51,574 Item Limits, 51,574 Item Head, 51,574 Event Part, 51,574 Market Part, 51,574 Class Skill Block, 51,574 Key Part, 51,574 Tail, 51,574 End Part, 51,574 Block, 444 Jewel Need Item, 3,380 Character Entry                                                                                                                                                                                              | 99        |
| 14     | 1256 to 1261   | `itemenchantoffset.dbss` | 618,908     | 51,574 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 13     | 1250           | `itemenchant.dbss`       | 81,559,717  | 51,277 Item Front, 51,277 Item Limits, 51,277 Item Head, 51,277 Event Part, 51,277 Market Part, 51,277 Class Skill Block, 51,277 Key Part, 51,277 Tail, 51,277 End Part, 51,277 Block, 444 Jewel Need Item, 3,380 Character Entry                                                                                                                                                                                              | 99        |
| 13     | 1250           | `itemenchantoffset.dbss` | 615,344     | 51,277 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 12     | 1230 to 1246   | `itemenchant.dbss`       | 108,017,889 | 51,234 Item Front, 51,234 Item Limits, 51,234 Item Head, 51,234 Event Part, 51,234 Market Part, 51,234 Class Skill Block, 51,234 Key Part, 51,234 Tail, 51,234 End Part, 51,234 Block, 444 Jewel Need Item, 3,410 Character Entry                                                                                                                                                                                              | 99        |
| 12     | 1230 to 1246   | `itemenchantoffset.dbss` | 614,828     | 51,234 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 11     | 1217 to 1226   | `itemenchant.dbss`       | 106,943,204 | 50,881 Item Front, 50,881 Item Limits, 50,881 Item Head, 50,881 Event Part, 50,881 Market Part, 50,881 Class Skill Block, 50,881 Key Part, 50,881 Tail, 50,881 End Part, 50,881 Block, 444 Jewel Need Item, 3,365 Character Entry                                                                                                                                                                                              | 99        |
| 11     | 1217 to 1226   | `itemenchantoffset.dbss` | 610,592     | 50,881 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 10     | 1210 to 1211   | `itemenchant.dbss`       | 103,961,159 | 49,937 Item Front, 49,937 Item Limits, 49,937 Item Head, 49,937 Event Part, 49,937 Market Part, 49,937 Class Skill Block, 49,937 Key Part, 49,937 Tail, 49,937 End Part, 49,937 Block, 442 Jewel Need Item, 3,364 Character Entry                                                                                                                                                                                              | 99        |
| 10     | 1210 to 1211   | `itemenchantoffset.dbss` | 599,264     | 49,937 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 9      | 1203 to 1208   | `itemenchant.dbss`       | 102,200,679 | 49,437 Item Front, 49,437 Item Limits, 49,437 Item Head, 49,437 Event Part, 49,437 Market Part, 49,437 Class Skill Block, 49,437 Key Part, 49,437 Tail, 49,437 End Part, 49,437 Block, 442 Jewel Need Item, 3,364 Character Entry                                                                                                                                                                                              | 99        |
| 9      | 1203 to 1208   | `itemenchantoffset.dbss` | 593,264     | 49,437 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 8      | 1192 to 1197   | `itemenchant.dbss`       | 100,082,837 | 48,609 Item Front, 48,609 Item Limits, 48,609 Item Head, 48,609 Event Part, 48,609 Market Part, 48,609 Class Skill Block, 48,609 Key Part, 48,609 Tail, 48,609 End Part, 48,609 Block, 442 Jewel Need Item, 3,362 Character Entry                                                                                                                                                                                              | 99        |
| 8      | 1192 to 1197   | `itemenchantoffset.dbss` | 583,328     | 48,609 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 7      | 1183 to 1187   | `itemenchant.dbss`       | 89,483,755  | 48,584 Item Front, 48,584 Item Limits, 48,584 Item Head, 48,584 Event Part, 48,584 Market Part, 48,584 Class Skill Block, 48,584 Key Part, 48,584 Tail, 48,584 End Part, 48,584 Block, 442 Jewel Need Item, 3,344 Character Entry                                                                                                                                                                                              | 99        |
| 7      | 1183 to 1187   | `itemenchantoffset.dbss` | 583,028     | 48,584 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 6      | 1173 to 1177   | `itemenchant.dbss`       | 89,306,911  | 48,512 Item Front, 48,512 Item Limits, 48,512 Item Head, 48,512 Event Part, 48,512 Market Part, 48,512 Class Skill Block, 48,512 Key Part, 48,512 Tail, 48,512 End Part, 48,512 Block, 442 Jewel Need Item, 3,343 Character Entry                                                                                                                                                                                              | 98        |
| 6      | 1173 to 1177   | `itemenchantoffset.dbss` | 582,164     | 48,512 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 5      | 1167           | `itemenchant.dbss`       | 89,049,279  | 48,424 Item Front, 48,424 Item Limits, 48,424 Item Head, 48,424 Event Part, 48,424 Market Part, 48,424 Class Skill Block, 48,424 Key Part, 48,424 Tail, 48,424 End Part, 48,424 Block, 442 Jewel Need Item, 3,343 Character Entry                                                                                                                                                                                              | 98        |
| 5      | 1167           | `itemenchantoffset.dbss` | 581,108     | 48,424 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 4      | 1164           | `itemenchant.dbss`       | 55,585,276  | 48,376 Item Front, 48,376 Item Limits, 48,376 Item Head, 48,376 Event Part, 48,376 Market Part, 48,376 Class Skill Block, 48,376 Key Part, 48,376 Tail, 48,376 End Part, 48,376 Block, 442 Jewel Need Item, 3,343 Character Entry                                                                                                                                                                                              | 98        |
| 4      | 1164           | `itemenchantoffset.dbss` | 580,532     | 48,376 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 3      | 1156           | `itemenchant.dbss`       | 46,947,939  | 46,836 Item Front, 46,836 Item Limits, 46,836 Item Head, 46,836 Event Part, 46,836 Market Part, 46,836 Class Skill Block, 46,836 Key Part, 46,836 Tail, 46,836 End Part, 46,836 Block, 442 Jewel Need Item, 3,342 Character Entry                                                                                                                                                                                              | 98        |
| 3      | 1156           | `itemenchantoffset.dbss` | 562,052     | 46,836 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 2      | 1118 to 1149   | `itemenchant.dbss`       | 46,505,169  | 46,720 Item Front, 46,720 Item Limits, 46,720 Item Head, 46,720 Event Part, 46,720 Market Part, 46,720 Class Skill Block, 46,720 Key Part, 46,720 Tail, 46,720 End Part, 46,720 Block, 442 Jewel Need Item, 3,341 Character Entry                                                                                                                                                                                              | 98        |
| 2      | 1118 to 1149   | `itemenchantoffset.dbss` | 560,660     | 46,720 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |
| 1      | 1096 to 1109   | `itemenchant.dbss`       | 84,525,215  | 65,684 Item Front, 65,684 Item Limits, 65,684 Item Head, 65,684 Event Part, 65,684 Market Part, 46,118 Enchant Part, 65,684 Class Skill Block, 65,684 Key Part, 65,684 End Part, 65,684 Block, 440 Jewel Need Item, 3,324 Character Entry                                                                                                                                                                                      | 98        |
| 1      | 1096 to 1109   | `itemenchantoffset.dbss` | 788,228     | 65,684 Offset Row                                                                                                                                                                                                                                                                                                                                                                                                              | 12        |

| Layout | File                     | Known                 | Unknown              |
| ------ | ------------------------ | --------------------- | -------------------- |
| 58     | `itemenchant.dbss`       | 200,655,007 B (97.2%) | 5,834,020 B (2.8%)   |
| 58     | `itemenchantoffset.dbss` | 2,057,168 B (100.0%)  | 0 B (0.0%)           |
| 57     | `itemenchant.dbss`       | 198,055,159 B (97.2%) | 5,785,978 B (2.8%)   |
| 57     | `itemenchantoffset.dbss` | 2,040,656 B (100.0%)  | 0 B (0.0%)           |
| 56     | `itemenchant.dbss`       | 197,323,206 B (96.9%) | 6,266,643 B (3.1%)   |
| 56     | `itemenchantoffset.dbss` | 2,031,080 B (100.0%)  | 0 B (0.0%)           |
| 55     | `itemenchant.dbss`       | 196,467,345 B (97.2%) | 5,745,448 B (2.8%)   |
| 55     | `itemenchantoffset.dbss` | 2,026,340 B (100.0%)  | 0 B (0.0%)           |
| 54     | `itemenchant.dbss`       | 196,859,969 B (97.8%) | 4,376,926 B (2.2%)   |
| 54     | `itemenchantoffset.dbss` | 2,018,216 B (100.0%)  | 0 B (0.0%)           |
| 53     | `itemenchant.dbss`       | 196,789,846 B (97.8%) | 4,375,314 B (2.2%)   |
| 53     | `itemenchantoffset.dbss` | 2,017,472 B (100.0%)  | 0 B (0.0%)           |
| 52     | `itemenchant.dbss`       | 194,418,710 B (97.8%) | 4,320,870 B (2.2%)   |
| 52     | `itemenchantoffset.dbss` | 1,992,344 B (100.0%)  | 0 B (0.0%)           |
| 51     | `itemenchant.dbss`       | 193,822,204 B (97.8%) | 4,320,636 B (2.2%)   |
| 51     | `itemenchantoffset.dbss` | 1,992,236 B (100.0%)  | 0 B (0.0%)           |
| 50     | `itemenchant.dbss`       | 191,560,286 B (97.8%) | 4,314,656 B (2.2%)   |
| 50     | `itemenchantoffset.dbss` | 1,989,476 B (100.0%)  | 0 B (0.0%)           |
| 49     | `itemenchant.dbss`       | 190,997,644 B (97.8%) | 4,331,190 B (2.2%)   |
| 49     | `itemenchantoffset.dbss` | 1,997,096 B (100.0%)  | 0 B (0.0%)           |
| 48     | `itemenchant.dbss`       | 191,651,153 B (97.8%) | 4,329,472 B (2.2%)   |
| 48     | `itemenchantoffset.dbss` | 1,996,100 B (100.0%)  | 0 B (0.0%)           |
| 47     | `itemenchant.dbss`       | 190,153,066 B (97.9%) | 4,096,016 B (2.1%)   |
| 47     | `itemenchantoffset.dbss` | 1,963,892 B (100.0%)  | 0 B (0.0%)           |
| 46     | `itemenchant.dbss`       | 182,411,500 B (98.1%) | 3,609,658 B (1.9%)   |
| 46     | `itemenchantoffset.dbss` | 1,880,828 B (100.0%)  | 0 B (0.0%)           |
| 45     | `itemenchant.dbss`       | 167,505,071 B (98.0%) | 3,367,444 B (2.0%)   |
| 45     | `itemenchantoffset.dbss` | 1,754,756 B (100.0%)  | 0 B (0.0%)           |
| 44     | `itemenchant.dbss`       | 161,572,382 B (98.0%) | 3,256,979 B (2.0%)   |
| 44     | `itemenchantoffset.dbss` | 1,697,120 B (100.0%)  | 0 B (0.0%)           |
| 43     | `itemenchant.dbss`       | 159,734,287 B (98.0%) | 3,246,629 B (2.0%)   |
| 43     | `itemenchantoffset.dbss` | 1,691,720 B (100.0%)  | 0 B (0.0%)           |
| 42     | `itemenchant.dbss`       | 146,867,620 B (98.0%) | 3,024,618 B (2.0%)   |
| 42     | `itemenchantoffset.dbss` | 1,575,884 B (100.0%)  | 0 B (0.0%)           |
| 41     | `itemenchant.dbss`       | 147,411,851 B (98.1%) | 2,883,630 B (1.9%)   |
| 41     | `itemenchantoffset.dbss` | 1,570,616 B (100.0%)  | 0 B (0.0%)           |
| 40     | `itemenchant.dbss`       | 143,699,327 B (98.2%) | 2,689,979 B (1.8%)   |
| 40     | `itemenchantoffset.dbss` | 1,534,904 B (100.0%)  | 0 B (0.0%)           |
| 39     | `itemenchant.dbss`       | 275,391,031 B (99.0%) | 2,666,060 B (1.0%)   |
| 39     | `itemenchantoffset.dbss` | 1,521,236 B (100.0%)  | 0 B (0.0%)           |
| 38     | `itemenchant.dbss`       | 275,447,768 B (98.7%) | 3,680,289 B (1.3%)   |
| 38     | `itemenchantoffset.dbss` | 1,520,888 B (100.0%)  | 0 B (0.0%)           |
| 37     | `itemenchant.dbss`       | 223,025,651 B (98.4%) | 3,660,366 B (1.6%)   |
| 37     | `itemenchantoffset.dbss` | 1,512,644 B (100.0%)  | 0 B (0.0%)           |
| 36     | `itemenchant.dbss`       | 222,929,202 B (98.4%) | 3,533,754 B (1.6%)   |
| 36     | `itemenchantoffset.dbss` | 1,512,404 B (100.0%)  | 0 B (0.0%)           |
| 35     | `itemenchant.dbss`       | 216,912,526 B (98.4%) | 3,438,442 B (1.6%)   |
| 35     | `itemenchantoffset.dbss` | 1,471,556 B (100.0%)  | 0 B (0.0%)           |
| 34     | `itemenchant.dbss`       | 211,494,693 B (98.4%) | 3,347,870 B (1.6%)   |
| 34     | `itemenchantoffset.dbss` | 1,433,432 B (100.0%)  | 0 B (0.0%)           |
| 33     | `itemenchant.dbss`       | 205,038,139 B (98.4%) | 3,263,200 B (1.6%)   |
| 33     | `itemenchantoffset.dbss` | 1,397,144 B (100.0%)  | 0 B (0.0%)           |
| 32     | `itemenchant.dbss`       | 202,468,365 B (99.1%) | 1,842,074 B (0.9%)   |
| 32     | `itemenchantoffset.dbss` | 1,379,312 B (100.0%)  | 0 B (0.0%)           |
| 31     | `itemenchant.dbss`       | 196,299,585 B (99.1%) | 1,813,098 B (0.9%)   |
| 31     | `itemenchantoffset.dbss` | 1,357,580 B (100.0%)  | 0 B (0.0%)           |
| 30     | `itemenchant.dbss`       | 176,142,003 B (99.1%) | 1,537,816 B (0.9%)   |
| 30     | `itemenchantoffset.dbss` | 1,228,028 B (100.0%)  | 0 B (0.0%)           |
| 29     | `itemenchant.dbss`       | 170,268,037 B (99.1%) | 1,523,176 B (0.9%)   |
| 29     | `itemenchantoffset.dbss` | 1,216,508 B (100.0%)  | 0 B (0.0%)           |
| 28     | `itemenchant.dbss`       | 169,645,233 B (99.1%) | 1,518,554 B (0.9%)   |
| 28     | `itemenchantoffset.dbss` | 1,212,812 B (100.0%)  | 0 B (0.0%)           |
| 27     | `itemenchant.dbss`       | 125,038,711 B (99.1%) | 1,184,810 B (0.9%)   |
| 27     | `itemenchantoffset.dbss` | 945,860 B (100.0%)    | 0 B (0.0%)           |
| 26     | `itemenchant.dbss`       | 110,883,640 B (99.1%) | 1,058,541 B (0.9%)   |
| 26     | `itemenchantoffset.dbss` | 845,000 B (100.0%)    | 0 B (0.0%)           |
| 25     | `itemenchant.dbss`       | 109,659,780 B (98.9%) | 1,187,138 B (1.1%)   |
| 25     | `itemenchantoffset.dbss` | 836,372 B (100.0%)    | 0 B (0.0%)           |
| 24     | `itemenchant.dbss`       | 105,875,050 B (98.9%) | 1,153,937 B (1.1%)   |
| 24     | `itemenchantoffset.dbss` | 812,936 B (100.0%)    | 0 B (0.0%)           |
| 23     | `itemenchant.dbss`       | 101,183,552 B (98.9%) | 1,104,786 B (1.1%)   |
| 23     | `itemenchantoffset.dbss` | 778,244 B (100.0%)    | 0 B (0.0%)           |
| 22     | `itemenchant.dbss`       | 100,248,543 B (98.7%) | 1,356,754 B (1.3%)   |
| 22     | `itemenchantoffset.dbss` | 773,996 B (100.0%)    | 0 B (0.0%)           |
| 21     | `itemenchant.dbss`       | 99,174,467 B (98.7%)  | 1,346,362 B (1.3%)   |
| 21     | `itemenchantoffset.dbss` | 768,068 B (100.0%)    | 0 B (0.0%)           |
| 20     | `itemenchant.dbss`       | 95,894,512 B (98.7%)  | 1,307,490 B (1.3%)   |
| 20     | `itemenchantoffset.dbss` | 745,868 B (100.0%)    | 0 B (0.0%)           |
| 19     | `itemenchant.dbss`       | 81,805,710 B (98.6%)  | 1,126,549 B (1.4%)   |
| 19     | `itemenchantoffset.dbss` | 642,488 B (100.0%)    | 0 B (0.0%)           |
| 18     | `itemenchant.dbss`       | 80,997,126 B (98.6%)  | 1,117,225 B (1.4%)   |
| 18     | `itemenchantoffset.dbss` | 637,160 B (100.0%)    | 0 B (0.0%)           |
| 17     | `itemenchant.dbss`       | 79,216,452 B (98.6%)  | 1,094,390 B (1.4%)   |
| 17     | `itemenchantoffset.dbss` | 624,116 B (100.0%)    | 0 B (0.0%)           |
| 16     | `itemenchant.dbss`       | 79,103,889 B (98.6%)  | 1,093,613 B (1.4%)   |
| 16     | `itemenchantoffset.dbss` | 623,672 B (100.0%)    | 0 B (0.0%)           |
| 15     | `itemenchant.dbss`       | 78,403,475 B (98.6%)  | 1,085,142 B (1.4%)   |
| 15     | `itemenchantoffset.dbss` | 618,836 B (100.0%)    | 0 B (0.0%)           |
| 14     | `itemenchant.dbss`       | 80,728,518 B (98.7%)  | 1,085,268 B (1.3%)   |
| 14     | `itemenchantoffset.dbss` | 618,908 B (100.0%)    | 0 B (0.0%)           |
| 13     | `itemenchant.dbss`       | 80,275,578 B (98.4%)  | 1,284,139 B (1.6%)   |
| 13     | `itemenchantoffset.dbss` | 615,344 B (100.0%)    | 0 B (0.0%)           |
| 12     | `itemenchant.dbss`       | 100,791,681 B (93.3%) | 7,226,208 B (6.7%)   |
| 12     | `itemenchantoffset.dbss` | 614,828 B (100.0%)    | 0 B (0.0%)           |
| 11     | `itemenchant.dbss`       | 99,970,299 B (93.5%)  | 6,972,905 B (6.5%)   |
| 11     | `itemenchantoffset.dbss` | 610,592 B (100.0%)    | 0 B (0.0%)           |
| 10     | `itemenchant.dbss`       | 97,517,090 B (93.8%)  | 6,444,069 B (6.2%)   |
| 10     | `itemenchantoffset.dbss` | 599,264 B (100.0%)    | 0 B (0.0%)           |
| 9      | `itemenchant.dbss`       | 96,018,858 B (94.0%)  | 6,181,821 B (6.0%)   |
| 9      | `itemenchantoffset.dbss` | 593,264 B (100.0%)    | 0 B (0.0%)           |
| 8      | `itemenchant.dbss`       | 94,004,518 B (93.9%)  | 6,078,319 B (6.1%)   |
| 8      | `itemenchantoffset.dbss` | 583,328 B (100.0%)    | 0 B (0.0%)           |
| 7      | `itemenchant.dbss`       | 83,408,561 B (93.2%)  | 6,075,194 B (6.8%)   |
| 7      | `itemenchantoffset.dbss` | 583,028 B (100.0%)    | 0 B (0.0%)           |
| 6      | `itemenchant.dbss`       | 83,240,717 B (93.2%)  | 6,066,194 B (6.8%)   |
| 6      | `itemenchantoffset.dbss` | 582,164 B (100.0%)    | 0 B (0.0%)           |
| 5      | `itemenchant.dbss`       | 82,994,085 B (93.2%)  | 6,055,194 B (6.8%)   |
| 5      | `itemenchantoffset.dbss` | 581,108 B (100.0%)    | 0 B (0.0%)           |
| 4      | `itemenchant.dbss`       | 49,536,082 B (89.1%)  | 6,049,194 B (10.9%)  |
| 4      | `itemenchantoffset.dbss` | 580,532 B (100.0%)    | 0 B (0.0%)           |
| 3      | `itemenchant.dbss`       | 41,653,277 B (88.7%)  | 5,294,662 B (11.3%)  |
| 3      | `itemenchantoffset.dbss` | 562,052 B (100.0%)    | 0 B (0.0%)           |
| 2      | `itemenchant.dbss`       | 41,410,495 B (89.0%)  | 5,094,674 B (11.0%)  |
| 2      | `itemenchantoffset.dbss` | 560,660 B (100.0%)    | 0 B (0.0%)           |
| 1      | `itemenchant.dbss`       | 59,800,463 B (70.7%)  | 24,724,752 B (29.3%) |
| 1      | `itemenchantoffset.dbss` | 788,228 B (100.0%)    | 0 B (0.0%)           |

Every client the doc check read, and the layout its files fit.

| Client | Result    | Checked against |
| ------ | --------- | --------------- |
| 3569   | Layout 58 | `cab545433a14`  |
| 3561   | Layout 58 | `cab545433a14`  |
| 3537   | Layout 57 | `cab545433a14`  |
| 3483   | Layout 57 | `cab545433a14`  |
| 3482   | Layout 57 | `cab545433a14`  |
| 3474   | Layout 57 | `cab545433a14`  |
| 3473   | Layout 57 | `cab545433a14`  |
| 3464   | Layout 57 | `cab545433a14`  |
| 3458   | Layout 57 | `cab545433a14`  |
| 3454   | Layout 57 | `cab545433a14`  |
| 3444   | Layout 57 | `cab545433a14`  |
| 3435   | Layout 57 | `cab545433a14`  |
| 3426   | Layout 56 | `cab545433a14`  |
| 3418   | Layout 55 | `cab545433a14`  |
| 3412   | Layout 55 | `cab545433a14`  |
| 3402   | Layout 54 | `cab545433a14`  |
| 3396   | Layout 53 | `cab545433a14`  |
| 3387   | Layout 52 | `cab545433a14`  |
| 3381   | Layout 51 | `cab545433a14`  |
| 3373   | Layout 50 | `cab545433a14`  |
| 3364   | Layout 50 | `cab545433a14`  |
| 3356   | Layout 50 | `cab545433a14`  |
| 3349   | Layout 50 | `cab545433a14`  |
| 3342   | Layout 50 | `cab545433a14`  |
| 3335   | Layout 50 | `cab545433a14`  |
| 3326   | Layout 50 | `cab545433a14`  |
| 3321   | Layout 50 | `cab545433a14`  |
| 3314   | Layout 50 | `cab545433a14`  |
| 3303   | Layout 50 | `cab545433a14`  |
| 3302   | Layout 50 | `cab545433a14`  |
| 3293   | Layout 50 | `cab545433a14`  |
| 3283   | Layout 50 | `cab545433a14`  |
| 3275   | Layout 50 | `cab545433a14`  |
| 3267   | Layout 50 | `cab545433a14`  |
| 3258   | Layout 50 | `cab545433a14`  |
| 3251   | Layout 50 | `cab545433a14`  |
| 3242   | Layout 50 | `cab545433a14`  |
| 3235   | Layout 50 | `cab545433a14`  |
| 3229   | Layout 50 | `cab545433a14`  |
| 3212   | Layout 50 | `cab545433a14`  |
| 3203   | Layout 50 | `cab545433a14`  |
| 3193   | Layout 49 | `cab545433a14`  |
| 3186   | Layout 49 | `cab545433a14`  |
| 3177   | Layout 49 | `cab545433a14`  |
| 3169   | Layout 48 | `cab545433a14`  |
| 3158   | Layout 48 | `cab545433a14`  |
| 3151   | Layout 48 | `cab545433a14`  |
| 3144   | Layout 48 | `cab545433a14`  |
| 3133   | Layout 48 | `cab545433a14`  |
| 3125   | Layout 48 | `cab545433a14`  |
| 3118   | Layout 48 | `cab545433a14`  |
| 3111   | Layout 48 | `cab545433a14`  |
| 3103   | Layout 48 | `cab545433a14`  |
| 3095   | Layout 48 | `cab545433a14`  |
| 3086   | Layout 48 | `cab545433a14`  |
| 3072   | Layout 48 | `cab545433a14`  |
| 3062   | Layout 48 | `cab545433a14`  |
| 3052   | Layout 48 | `cab545433a14`  |
| 3045   | Layout 48 | `cab545433a14`  |
| 3037   | Layout 48 | `cab545433a14`  |
| 3030   | Layout 47 | `cab545433a14`  |
| 3021   | Layout 47 | `cab545433a14`  |
| 3012   | Layout 47 | `cab545433a14`  |
| 3002   | Layout 47 | `cab545433a14`  |
| 2995   | Layout 47 | `cab545433a14`  |
| 2987   | Layout 47 | `cab545433a14`  |
| 2978   | Layout 47 | `cab545433a14`  |
| 2970   | Layout 47 | `cab545433a14`  |
| 2959   | Layout 47 | `cab545433a14`  |
| 2951   | Layout 47 | `cab545433a14`  |
| 2942   | Layout 47 | `cab545433a14`  |
| 2935   | Layout 47 | `cab545433a14`  |
| 2932   | Layout 47 | `cab545433a14`  |
| 2923   | Layout 47 | `cab545433a14`  |
| 2919   | Layout 47 | `cab545433a14`  |
| 2907   | Layout 47 | `cab545433a14`  |
| 2900   | Layout 47 | `cab545433a14`  |
| 2891   | Layout 46 | `cab545433a14`  |
| 2882   | Layout 46 | `cab545433a14`  |
| 2872   | Layout 46 | `cab545433a14`  |
| 2863   | Layout 46 | `cab545433a14`  |
| 2855   | Layout 46 | `cab545433a14`  |
| 2849   | Layout 46 | `cab545433a14`  |
| 2844   | Layout 46 | `cab545433a14`  |
| 2834   | Layout 46 | `cab545433a14`  |
| 2825   | Layout 46 | `cab545433a14`  |
| 2819   | Layout 46 | `cab545433a14`  |
| 2811   | Layout 46 | `cab545433a14`  |
| 2803   | Layout 46 | `cab545433a14`  |
| 2794   | Layout 46 | `cab545433a14`  |
| 2783   | Layout 46 | `cab545433a14`  |
| 2774   | Layout 46 | `cab545433a14`  |
| 2765   | Layout 46 | `cab545433a14`  |
| 2756   | Layout 46 | `cab545433a14`  |
| 2750   | Layout 46 | `cab545433a14`  |
| 2743   | Layout 46 | `cab545433a14`  |
| 2736   | Layout 46 | `cab545433a14`  |
| 2726   | Layout 46 | `cab545433a14`  |
| 2717   | Layout 46 | `cab545433a14`  |
| 2709   | Layout 46 | `cab545433a14`  |
| 2703   | Layout 46 | `cab545433a14`  |
| 2695   | Layout 46 | `cab545433a14`  |
| 2684   | Layout 46 | `cab545433a14`  |
| 2672   | Layout 46 | `cab545433a14`  |
| 2665   | Layout 46 | `cab545433a14`  |
| 2657   | Layout 46 | `cab545433a14`  |
| 2649   | Layout 46 | `cab545433a14`  |
| 2644   | Layout 46 | `cab545433a14`  |
| 2637   | Layout 46 | `cab545433a14`  |
| 2629   | Layout 46 | `cab545433a14`  |
| 2619   | Layout 46 | `cab545433a14`  |
| 2612   | Layout 46 | `cab545433a14`  |
| 2606   | Layout 46 | `cab545433a14`  |
| 2602   | Layout 46 | `cab545433a14`  |
| 2601   | Layout 46 | `cab545433a14`  |
| 2592   | Layout 45 | `cab545433a14`  |
| 2583   | Layout 45 | `cab545433a14`  |
| 2575   | Layout 45 | `cab545433a14`  |
| 2567   | Layout 45 | `cab545433a14`  |
| 2560   | Layout 45 | `cab545433a14`  |
| 2553   | Layout 45 | `cab545433a14`  |
| 2545   | Layout 45 | `cab545433a14`  |
| 2538   | Layout 45 | `cab545433a14`  |
| 2529   | Layout 45 | `cab545433a14`  |
| 2519   | Layout 45 | `cab545433a14`  |
| 2513   | Layout 45 | `cab545433a14`  |
| 2510   | Layout 45 | `cab545433a14`  |
| 2507   | Layout 45 | `cab545433a14`  |
| 2503   | Layout 45 | `cab545433a14`  |
| 2498   | Layout 45 | `cab545433a14`  |
| 2492   | Layout 44 | `cab545433a14`  |
| 2487   | Layout 44 | `cab545433a14`  |
| 2480   | Layout 44 | `cab545433a14`  |
| 2474   | Layout 44 | `cab545433a14`  |
| 2468   | Layout 44 | `cab545433a14`  |
| 2460   | Layout 44 | `cab545433a14`  |
| 2453   | Layout 44 | `cab545433a14`  |
| 2444   | Layout 44 | `cab545433a14`  |
| 2438   | Layout 43 | `cab545433a14`  |
| 2434   | Layout 43 | `cab545433a14`  |
| 2429   | Layout 43 | `cab545433a14`  |
| 2421   | Layout 43 | `cab545433a14`  |
| 2414   | Layout 43 | `cab545433a14`  |
| 2407   | Layout 43 | `cab545433a14`  |
| 2401   | Layout 43 | `cab545433a14`  |
| 2397   | Layout 43 | `cab545433a14`  |
| 2393   | Layout 43 | `cab545433a14`  |
| 2384   | Layout 43 | `cab545433a14`  |
| 2378   | Layout 43 | `cab545433a14`  |
| 2372   | Layout 43 | `cab545433a14`  |
| 2358   | Layout 43 | `cab545433a14`  |
| 2352   | Layout 43 | `cab545433a14`  |
| 2347   | Layout 43 | `cab545433a14`  |
| 2343   | Layout 43 | `cab545433a14`  |
| 2335   | Layout 43 | `cab545433a14`  |
| 2327   | Layout 43 | `cab545433a14`  |
| 2324   | Layout 43 | `cab545433a14`  |
| 2319   | Layout 43 | `cab545433a14`  |
| 2313   | Layout 43 | `cab545433a14`  |
| 2308   | Layout 43 | `cab545433a14`  |
| 2302   | Layout 43 | `cab545433a14`  |
| 2295   | Layout 42 | `cab545433a14`  |
| 2290   | Layout 42 | `cab545433a14`  |
| 2284   | Layout 42 | `cab545433a14`  |
| 2276   | Layout 42 | `cab545433a14`  |
| 2269   | Layout 42 | `cab545433a14`  |
| 2259   | Layout 42 | `cab545433a14`  |
| 2250   | Layout 41 | `cab545433a14`  |
| 2243   | Layout 41 | `cab545433a14`  |
| 2235   | Layout 41 | `cab545433a14`  |
| 2229   | Layout 41 | `cab545433a14`  |
| 2224   | Layout 41 | `cab545433a14`  |
| 2218   | Layout 41 | `cab545433a14`  |
| 2215   | Layout 40 | `cab545433a14`  |
| 2207   | Layout 40 | `cab545433a14`  |
| 2203   | Layout 40 | `cab545433a14`  |
| 2196   | Layout 40 | `cab545433a14`  |
| 2192   | Layout 39 | `cab545433a14`  |
| 2189   | Layout 39 | `cab545433a14`  |
| 2183   | Layout 38 | `cab545433a14`  |
| 2179   | Layout 38 | `cab545433a14`  |
| 2171   | Layout 38 | `cab545433a14`  |
| 2163   | Layout 38 | `cab545433a14`  |
| 2156   | Layout 38 | `cab545433a14`  |
| 2151   | Layout 38 | `cab545433a14`  |
| 2147   | Layout 37 | `cab545433a14`  |
| 2142   | Layout 37 | `cab545433a14`  |
| 2138   | Layout 36 | `cab545433a14`  |
| 2134   | Layout 36 | `cab545433a14`  |
| 2130   | Layout 36 | `cab545433a14`  |
| 2122   | Layout 36 | `cab545433a14`  |
| 2107   | Layout 36 | `cab545433a14`  |
| 2098   | Layout 35 | `cab545433a14`  |
| 2089   | Layout 35 | `cab545433a14`  |
| 2081   | Layout 34 | `cab545433a14`  |
| 2073   | Layout 34 | `cab545433a14`  |
| 2067   | Layout 33 | `cab545433a14`  |
| 2063   | Layout 33 | `cab545433a14`  |
| 2059   | Layout 33 | `cab545433a14`  |
| 2052   | Layout 33 | `cab545433a14`  |
| 2044   | Layout 33 | `cab545433a14`  |
| 2039   | Layout 33 | `cab545433a14`  |
| 2032   | Layout 33 | `cab545433a14`  |
| 2025   | Layout 33 | `cab545433a14`  |
| 2011   | Layout 33 | `cab545433a14`  |
| 2005   | Layout 33 | `cab545433a14`  |
| 2000   | Layout 33 | `cab545433a14`  |
| 1996   | Layout 33 | `cab545433a14`  |
| 1991   | Layout 32 | `cab545433a14`  |
| 1985   | Layout 32 | `cab545433a14`  |
| 1980   | Layout 32 | `cab545433a14`  |
| 1969   | Layout 32 | `cab545433a14`  |
| 1964   | Layout 32 | `cab545433a14`  |
| 1958   | Layout 32 | `cab545433a14`  |
| 1950   | Layout 32 | `cab545433a14`  |
| 1945   | Layout 32 | `cab545433a14`  |
| 1937   | Layout 32 | `cab545433a14`  |
| 1933   | Layout 32 | `cab545433a14`  |
| 1927   | Layout 31 | `cab545433a14`  |
| 1921   | Layout 31 | `cab545433a14`  |
| 1914   | Layout 31 | `cab545433a14`  |
| 1908   | Layout 31 | `cab545433a14`  |
| 1897   | Layout 31 | `cab545433a14`  |
| 1892   | Layout 31 | `cab545433a14`  |
| 1886   | Layout 31 | `cab545433a14`  |
| 1881   | Layout 31 | `cab545433a14`  |
| 1871   | Layout 31 | `cab545433a14`  |
| 1866   | Layout 31 | `cab545433a14`  |
| 1862   | Layout 31 | `cab545433a14`  |
| 1854   | Layout 31 | `cab545433a14`  |
| 1846   | Layout 31 | `cab545433a14`  |
| 1838   | Layout 31 | `cab545433a14`  |
| 1832   | Layout 31 | `cab545433a14`  |
| 1826   | Layout 30 | `cab545433a14`  |
| 1822   | Layout 30 | `cab545433a14`  |
| 1818   | Layout 30 | `cab545433a14`  |
| 1804   | Layout 30 | `cab545433a14`  |
| 1794   | Layout 30 | `cab545433a14`  |
| 1790   | Layout 30 | `cab545433a14`  |
| 1784   | Layout 29 | `cab545433a14`  |
| 1774   | Layout 29 | `cab545433a14`  |
| 1771   | Layout 29 | `cab545433a14`  |
| 1762   | Layout 29 | `cab545433a14`  |
| 1759   | Layout 29 | `cab545433a14`  |
| 1754   | Layout 29 | `cab545433a14`  |
| 1749   | Layout 28 | `cab545433a14`  |
| 1743   | Layout 28 | `cab545433a14`  |
| 1737   | Layout 28 | `cab545433a14`  |
| 1731   | Layout 28 | `cab545433a14`  |
| 1725   | Layout 28 | `cab545433a14`  |
| 1717   | Layout 28 | `cab545433a14`  |
| 1710   | Layout 27 | `cab545433a14`  |
| 1704   | Layout 27 | `cab545433a14`  |
| 1698   | Layout 27 | `cab545433a14`  |
| 1690   | Layout 27 | `cab545433a14`  |
| 1685   | Layout 27 | `cab545433a14`  |
| 1680   | Layout 27 | `cab545433a14`  |
| 1674   | Layout 27 | `cab545433a14`  |
| 1668   | Layout 27 | `cab545433a14`  |
| 1659   | Layout 27 | `cab545433a14`  |
| 1649   | Layout 27 | `cab545433a14`  |
| 1642   | Layout 27 | `cab545433a14`  |
| 1636   | Layout 27 | `cab545433a14`  |
| 1628   | Layout 27 | `cab545433a14`  |
| 1622   | Layout 27 | `cab545433a14`  |
| 1614   | Layout 27 | `cab545433a14`  |
| 1608   | Layout 27 | `cab545433a14`  |
| 1602   | Layout 27 | `cab545433a14`  |
| 1598   | Layout 27 | `cab545433a14`  |
| 1594   | Layout 27 | `cab545433a14`  |
| 1590   | Layout 27 | `cab545433a14`  |
| 1587   | Layout 27 | `cab545433a14`  |
| 1584   | Layout 27 | `cab545433a14`  |
| 1579   | Layout 27 | `cab545433a14`  |
| 1572   | Layout 27 | `cab545433a14`  |
| 1565   | Layout 27 | `cab545433a14`  |
| 1559   | Layout 27 | `cab545433a14`  |
| 1554   | Layout 27 | `cab545433a14`  |
| 1547   | Layout 27 | `cab545433a14`  |
| 1537   | Layout 27 | `cab545433a14`  |
| 1529   | Layout 26 | `cab545433a14`  |
| 1524   | Layout 26 | `cab545433a14`  |
| 1519   | Layout 26 | `cab545433a14`  |
| 1509   | Layout 26 | `cab545433a14`  |
| 1506   | Layout 26 | `cab545433a14`  |
| 1504   | Layout 26 | `cab545433a14`  |
| 1500   | Layout 26 | `cab545433a14`  |
| 1493   | Layout 25 | `cab545433a14`  |
| 1489   | Layout 25 | `cab545433a14`  |
| 1485   | Layout 25 | `cab545433a14`  |
| 1481   | Layout 26 | `cab545433a14`  |
| 1474   | Layout 24 | `cab545433a14`  |
| 1466   | Layout 24 | `cab545433a14`  |
| 1462   | Layout 24 | `cab545433a14`  |
| 1459   | Layout 23 | `cab545433a14`  |
| 1453   | Layout 23 | `cab545433a14`  |
| 1450   | Layout 23 | `cab545433a14`  |
| 1445   | Layout 22 | `cab545433a14`  |
| 1439   | Layout 22 | `cab545433a14`  |
| 1433   | Layout 21 | `cab545433a14`  |
| 1430   | Layout 21 | `cab545433a14`  |
| 1426   | Layout 21 | `cab545433a14`  |
| 1421   | Layout 21 | `cab545433a14`  |
| 1417   | Layout 20 | `cab545433a14`  |
| 1416   | Layout 20 | `cab545433a14`  |
| 1409   | Layout 20 | `cab545433a14`  |
| 1405   | Layout 20 | `cab545433a14`  |
| 1401   | Layout 20 | `cab545433a14`  |
| 1396   | Layout 20 | `cab545433a14`  |
| 1391   | Layout 20 | `cab545433a14`  |
| 1390   | Layout 20 | `cab545433a14`  |
| 1386   | Layout 20 | `cab545433a14`  |
| 1381   | Layout 20 | `cab545433a14`  |
| 1379   | Layout 20 | `cab545433a14`  |
| 1372   | Layout 20 | `cab545433a14`  |
| 1366   | Layout 20 | `cab545433a14`  |
| 1364   | Layout 20 | `cab545433a14`  |
| 1363   | Layout 20 | `cab545433a14`  |
| 1360   | Layout 20 | `cab545433a14`  |
| 1358   | Layout 20 | `cab545433a14`  |
| 1355   | Layout 20 | `cab545433a14`  |
| 1351   | Layout 20 | `cab545433a14`  |
| 1348   | Layout 20 | `cab545433a14`  |
| 1346   | Layout 20 | `cab545433a14`  |
| 1341   | Layout 20 | `cab545433a14`  |
| 1340   | Layout 20 | `cab545433a14`  |
| 1338   | Layout 20 | `cab545433a14`  |
| 1335   | Layout 20 | `cab545433a14`  |
| 1333   | Layout 20 | `cab545433a14`  |
| 1329   | Layout 20 | `cab545433a14`  |
| 1327   | Layout 20 | `cab545433a14`  |
| 1324   | Layout 19 | `cab545433a14`  |
| 1321   | Layout 19 | `cab545433a14`  |
| 1319   | Layout 18 | `cab545433a14`  |
| 1318   | Layout 18 | `cab545433a14`  |
| 1316   | Layout 18 | `cab545433a14`  |
| 1313   | Layout 18 | `cab545433a14`  |
| 1311   | Layout 18 | `cab545433a14`  |
| 1309   | Layout 18 | `cab545433a14`  |
| 1304   | Layout 18 | `cab545433a14`  |
| 1292   | Layout 17 | `cab545433a14`  |
| 1286   | Layout 16 | `cab545433a14`  |
| 1280   | Layout 16 | `cab545433a14`  |
| 1276   | Layout 16 | `cab545433a14`  |
| 1267   | Layout 15 | `cab545433a14`  |
| 1261   | Layout 14 | `cab545433a14`  |
| 1256   | Layout 14 | `cab545433a14`  |
| 1250   | Layout 13 | `cab545433a14`  |
| 1246   | Layout 12 | `cab545433a14`  |
| 1239   | Layout 12 | `cab545433a14`  |
| 1230   | Layout 12 | `cab545433a14`  |
| 1226   | Layout 11 | `cab545433a14`  |
| 1220   | Layout 11 | `cab545433a14`  |
| 1217   | Layout 11 | `cab545433a14`  |
| 1211   | Layout 10 | `cab545433a14`  |
| 1210   | Layout 10 | `cab545433a14`  |
| 1208   | Layout 9  | `cab545433a14`  |
| 1203   | Layout 9  | `cab545433a14`  |
| 1197   | Layout 8  | `cab545433a14`  |
| 1194   | Layout 8  | `cab545433a14`  |
| 1192   | Layout 8  | `cab545433a14`  |
| 1187   | Layout 7  | `cab545433a14`  |
| 1183   | Layout 7  | `cab545433a14`  |
| 1177   | Layout 6  | `cab545433a14`  |
| 1173   | Layout 6  | `cab545433a14`  |
| 1167   | Layout 5  | `cab545433a14`  |
| 1164   | Layout 4  | `cab545433a14`  |
| 1156   | Layout 3  | `cab545433a14`  |
| 1149   | Layout 2  | `cab545433a14`  |
| 1144   | Layout 2  | `cab545433a14`  |
| 1137   | Layout 2  | `cab545433a14`  |
| 1132   | Layout 2  | `cab545433a14`  |
| 1127   | Layout 2  | `cab545433a14`  |
| 1122   | Layout 2  | `cab545433a14`  |
| 1118   | Layout 2  | `cab545433a14`  |
| 1114   | No file   | `cab545433a14`  |
| 1109   | Layout 1  | `cab545433a14`  |
| 1102   | Layout 1  | `cab545433a14`  |
| 1096   | Layout 1  | `cab545433a14`  |
| 1088   | No file   | `cab545433a14`  |
| 1081   | No file   | `cab545433a14`  |
| 1076   | No file   | `cab545433a14`  |
| 1069   | No file   | `cab545433a14`  |
| 1064   | No file   | `cab545433a14`  |
| 1058   | No file   | `cab545433a14`  |
| 1051   | No file   | `cab545433a14`  |
| 1044   | No file   | `cab545433a14`  |
| 1036   | No file   | `cab545433a14`  |
| 1026   | No file   | `cab545433a14`  |
| 1016   | No file   | `cab545433a14`  |
| 1009   | No file   | `cab545433a14`  |
| 1005   | No file   | `cab545433a14`  |
| 1000   | No file   | `cab545433a14`  |
| 998    | No file   | `cab545433a14`  |
| 990    | No file   | `cab545433a14`  |
| 979    | No file   | `cab545433a14`  |
| 972    | No file   | `cab545433a14`  |
| 963    | No file   | `cab545433a14`  |
| 955    | No file   | `cab545433a14`  |
| 946    | No file   | `cab545433a14`  |
| 938    | No file   | `cab545433a14`  |
| 927    | No file   | `cab545433a14`  |
| 911    | No file   | `cab545433a14`  |
| 904    | No file   | `cab545433a14`  |
| 899    | No file   | `cab545433a14`  |
| 894    | No file   | `cab545433a14`  |
| 885    | No file   | `cab545433a14`  |
| 879    | No file   | `cab545433a14`  |
| 872    | No file   | `cab545433a14`  |
| 864    | No file   | `cab545433a14`  |
| 855    | No file   | `cab545433a14`  |
| 853    | No file   | `cab545433a14`  |
| 845    | No file   | `cab545433a14`  |
| 837    | No file   | `cab545433a14`  |
| 829    | No file   | `cab545433a14`  |
| 822    | No file   | `cab545433a14`  |
| 814    | No file   | `cab545433a14`  |
| 805    | No file   | `cab545433a14`  |
| 794    | No file   | `cab545433a14`  |
| 787    | No file   | `cab545433a14`  |
| 780    | No file   | `cab545433a14`  |
| 771    | No file   | `cab545433a14`  |
| 760    | No file   | `cab545433a14`  |
| 748    | No file   | `cab545433a14`  |
| 741    | No file   | `cab545433a14`  |
| 736    | No file   | `cab545433a14`  |
| 731    | No file   | `cab545433a14`  |
| 723    | No file   | `cab545433a14`  |
| 711    | No file   | `cab545433a14`  |
| 707    | No file   | `cab545433a14`  |
| 697    | No file   | `cab545433a14`  |
| 689    | No file   | `cab545433a14`  |
| 683    | No file   | `cab545433a14`  |
| 678    | No file   | `cab545433a14`  |
| 670    | No file   | `cab545433a14`  |
| 661    | No file   | `cab545433a14`  |
| 656    | No file   | `cab545433a14`  |
| 652    | No file   | `cab545433a14`  |
| 643    | No file   | `cab545433a14`  |
| 637    | No file   | `cab545433a14`  |
| 630    | No file   | `cab545433a14`  |
| 627    | No file   | `cab545433a14`  |
| 621    | No file   | `cab545433a14`  |
| 617    | No file   | `cab545433a14`  |
| 615    | No file   | `cab545433a14`  |
| 606    | No file   | `cab545433a14`  |
| 599    | No file   | `cab545433a14`  |
| 592    | No file   | `cab545433a14`  |
| 586    | No file   | `cab545433a14`  |
| 577    | No file   | `cab545433a14`  |
| 569    | No file   | `cab545433a14`  |
| 561    | No file   | `cab545433a14`  |
| 554    | No file   | `cab545433a14`  |
| 542    | No file   | `cab545433a14`  |
| 532    | No file   | `cab545433a14`  |
| 531    | No file   | `cab545433a14`  |
| 526    | No file   | `cab545433a14`  |
| 521    | No file   | `cab545433a14`  |
| 517    | No file   | `cab545433a14`  |
| 510    | No file   | `cab545433a14`  |
| 508    | No file   | `cab545433a14`  |
| 504    | No file   | `cab545433a14`  |
| 497    | No file   | `cab545433a14`  |
| 491    | No file   | `cab545433a14`  |
| 485    | No file   | `cab545433a14`  |
| 478    | No file   | `cab545433a14`  |
| 472    | No file   | `cab545433a14`  |
| 466    | No file   | `cab545433a14`  |
| 457    | No file   | `cab545433a14`  |
| 452    | No file   | `cab545433a14`  |
| 449    | No file   | `cab545433a14`  |
| 435    | No file   | `cab545433a14`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                          |
| ------------------------- | -------- | --------------------------------------------- |
| `itemenchantoffset.dbss`  | Required | Maps the packed key to a block offset and size |
| `languagedata_en.loc`     | Optional | Item name and description for the item ID (`str_type=0`, `str_id4` 0 and 1) |
| `skill.dbss`              | Optional | The buffs of `skill_key_1` and `skill_key_2`, through the `SKILL_BUFFS` lookup index |
| `lightstoneset.bss`       | Optional | The Lightstone sets an item counts toward, through the `LIGHTSTONE_SETS` lookup index |
| `jewelgroupstaticstatus.bss` | Optional | Crystal group name and preset limit for `crystal_group`; without it the column shows the number |

All multi-byte values are little-endian.

## Layout 58

Client 3561 added equipment slot 46, so the count that `equip_slot` and
`extended_slots` hold for "no slot" went from 46 to 47, and `extended_slots` and
the slot list in the Message Tail are a byte longer. No item of client 3561 uses
slot 46. `character_id` and the two fields of Character Entry are u32. Counts in the Notes are from the clients they name.

### File Layout

| Offset  | Type         | Field  | Notes |
| ------- | ------------ | ------ | ----- |
| `+0x00` | u32          | count  | Record count, matching the companion; observed 169,965 before 2026-09-27, 170,322 after |
| `+0x04` | Block[count] | blocks | Variable-length blocks, contiguous, in key order |

Blocks are addressed only through the companion. The first block starts at byte
`4`, and the last block ends exactly at end of file (203,540,909 bytes observed),
so the block stream is gap-free. The 2026-09-27 client file is 203,937,007 bytes.

### Block (variable: 0 bytes + parts, size from `itemenchantoffset.dbss`)

A block opens with its packed key and a header of fixed fields, then counted
lists, the Korean name and the icon path, and ends with the fields
[`itemenchantbackend.dbss`](itemenchantbackend_dbss.md) stores again. Each part
in the table ends with a list or a text, so the next one starts where it stopped.
I split the block there because the older layouts differ in a few parts each. On
client 3464 both copies of the key, at `+0x00` and in End Part, equal the offset
row's key in all 168,680 blocks. An earlier version of this doc called both the
item ID, which holds only for the level-0 blocks.

The fields from `original_price_rates` on are documented field by field in
`itemenchantbackend_dbss.md`, with their value counts. The Notes here name the
field of that doc where the hex in the name differs.

| Offset                | Type           | Field          | Notes |
| --------------------- | -------------- | -------------- | ----- |
| `+0x00`               | Item Head      | item_head      | See Item Head |
| `item_head+0x00`      | Key Part       | key_part       | See Key Part |
| `key_part+0x00`       | Message Part   | message_part   | See Message Part |
| `message_part+0x00`   | Price Part     | price_part     | See Price Part |
| `price_part+0x00`     | Popup Part     | popup_part     | See Popup Part |
| `popup_part+0x00`     | Character Part | character_part | See Character Part |
| `character_part+0x00` | Window Part    | window_part    | See Window Part |
| `window_part+0x00`    | Text Part      | text_part      | See Text Part |
| `text_part+0x00`      | End Part       | end_part       | See End Part |

Checked on Balacs Lunchbox (`9359`): `item_type` 2, `grade` 3, `weight`
1,000 (0.1 LT), `buy_price` 38,775, `sell_price` 1,551, and a non-zero
`skill_key_1`.

I checked the fields from `expiration_minutes` to `market_sub_category`
against bdocodex (2026-10-05, client 3458) on 16 items: Kzarka Gauntlet and
Longbow, Kharazad Necklace, Tuvala Helmet, Basteer Longsword, Black Stone,
Caphras Stone, Balacs Lunchbox, Magic Crystal of Infinity - Valor,
Inventory 30% DC Coupon, Cano Toadfish, Young Crow Earring, Kansha
Hexround, [Seraph] Glorious Arsha Purgatum (180 Days), Fiery Sovereign
Mareca and Deboreka Earring. Weight, buy, sell and repair price matched on
all of them, and `max_durability` on every item bdocodex shows durability
for (100 or 200).

- `expiration_minutes`: the coupon stores 4,320 (3 days, "must be
  registered within 3 days of receipt") and the 180-day Arsha 259,200.
- `vested_type` and `family_bound`: Basteer Longsword (`1`, `1`) shows
  "Bound when obtained (Family)", Kansha Hexround (`1`, `0`) "Bound when
  obtained (Character)", the Arsha (`2`, `0`) "Bound when equipped
  (Character)". bdocodex prints a plain "Bound when obtained" on every item
  with `0`. The tooltip script (`widget/tooltip/panel_tooltip_item`) picks
  the same texts: vested type `1` shows `LUA_TOOLTIP_ITEM_GETBIND_*`, `2`
  `LUA_TOOLTIP_ITEM_EQUIPBIND_*`, with `_FAMILY` when `isUserVested()`.
- `class_mask`: Kzarka Gauntlet `0x880000` is Striker and Mystic, Kzarka
  Longbow `0x10` Ranger, Basteer Longsword Warrior and Valkyrie, Kansha
  Hexround bit 35 Agent, the Arsha bit 32 Seraph and Fiery Sovereign Mareca
  bit 10 Corsair, all as bdocodex lists them.
- `personal_trade`: Balacs Lunchbox is the only one of the 16 at `1` and
  the only one bdocodex marks "Personal transaction available".
- `for_trade`: Cano Toadfish, which Trade Managers buy.
- `market_category`: Kzarka Gauntlet is `1`/`9` and Kzarka Longbow `1`/`2`,
  Gauntlet and Longbow in bdocodex's Main Weapon menu (Longsword, Longbow,
  Amulet, Axe, Blade, Shortsword, Staff, Kriegsmesser, Gauntlet).
- `trade_type`, from the bdocodex pages of two items per value:

  | Value | Base items | Examples | bdocodex |
  | ----: | ---------: | -------- | -------- |
  | 0 | 1,805 | Cano Toadfish, Coal Dust Pouch | Sold to Trade Managers |
  | 1 | 33 | Pumpkin Ghost Seed, Black Spirit Control Stone | "Selling this item will drop your Karma and amity of the trader" |
  | 3 | 54 | Apprentice's and Guru's Medicine Box | Delivered to the Imperial Crafting Delivery Manager |
  | 4 | 109 | Redfin Anthias, Opah, Ribbon Eel | Sold to Trade Managers or used for Cooking; what sets it apart from `0` is open |
  | 5 | 6 | [Guild] Balenosian Specialty, [Guild] Imperial Trade Package | Guild trade missions |

- `required_level`: every Dandelion Kamasylven Sword row stores `56`, the
  level its tooltip asks for in game (2026-10-05). Main weapons like Kzarka
  Gauntlet store `1`, and need no level.

bdo-data-extractor also names a max stack at `+0x65` and a Pearl Shop flag
at `+0xA4`. `+0x65` is the max level instead (see Field Names); `+0xA4` is
`is_cash`.

The skill keys are fixed fields, read at `+0xCC` and `+0xD0` whatever the
strings hold. Every enchant level of an item stores the same keys as its base
block (client 3458). Simple Cron Meal (`9692`) uses both: the buffs of its
two skills give the effects its tooltip lists on bdocodex (Combat EXP +20%,
Skill EXP +10%, Max HP +150, Back Attack and Critical Hit Extra Damage +5%,
Heatstroke/Hypothermia Resistance +10% and more). A few items store `1`
(skill 0 level 1), which has no `skill.dbss` record and links nothing.

The fixed part of this layout, and the names of `item_type`, `category`,
`grade` and the skill keys, come from
[bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor/blob/HEAD/FORMATS.md),
which decodes the whole header from `+0x00` to `+0xD4` (class mask, stack
size, market category, durability and more). The offsets above were checked
against this file; the name `category` was not.

The tooltip script shows dye slots only when `isDyeable()` is true and
`getDyeingPartCount()` is above 0, and "Cannot be dyed"
(`LUA_TOOLTIP_ITEM_DYE_DYEIMPOSSIBLE`) otherwise, so `dyeable` is one of two
conditions. Checked in game (2026-10-05):

- Kzarka Gauntlet, [Wizard] Canape Dagger and [Wizard] Python Boxer Briefs
  store `1`, and have 3, 3 and 1 dye slots.
- PEN: Sovereign Staff and Fallen God's Armor store `1` but say "Cannot be
  dyed", so they must have no dye parts.
- Obsidian Blackstar Armor stores `0` and says "Cannot be dyed".
- All 553 accessories store `0`, and accessories cannot be dyed. Wagon
  covers, lamps and wheels store `1`, the parts the dye window's wagon tab
  offers (`LUA_DYENEW_DYEPART_CARRIAGE_*`).

The part count is not in this block: no header byte, and none of the 18
bytes after the icon, holds 3 for the dagger and 1 for the briefs.
bdo-data-extractor calls `+0xAC` the dye parts, but the dagger and the
briefs store `0` there and the staff `1`; it is `repair_endurance_count`.

### Item Head (variable: 207 bytes + counted bytes and class skills)

The header holds one counted field, `sub_type_count`, followed by that many bytes
(`sub_types`). The header offsets this doc gives from `+0x61` on hold for
blocks where its count is `0`; every field after it moves by the count. In the
table those fields count from the end of `sub_types`. On
client 3464 the count is `1` in 740 blocks and `4` in one (all levels; 120
base items with `1`, Ashen Crow Horse Gear with `4`), all of them mount or
ship gear: horse and donkey barding, saddles, stirrups, champrons and
horseshoes, Oquilla and Epheria Carrack parts, Galley parts. Read at the
fixed offsets, the 120 base items with `1` named character `1`, cast skill
key `1` and stored `0xFFFFFF00` at `+0x65`; read past the count they name no
character, cast no skill and store `0x7FFFFFFF` like other gear. Required
level, dyeable and durability change with them.

| Offset           | Type                                      | Field            | Notes |
| ---------------- | ----------------------------------------- | ---------------- | ----- |
| `+0x00`          | Item Front                                | item_front       | See Item Front |
| `+0x5E`          | u32                                       | sub_type_count   | Count, followed by that many bytes. `0` except on mount and ship gear, see above. The bytes are `1` to `4` on the Epheria Carrack parts, matching Advance, Balance, Volante and Valor, and `1, 4, 5, 10` on Ashen Crow Horse Gear |
| `+0x62`          | u8[sub_type_count]                        | sub_types        | Absent in most blocks |
| `sub_types+0x00` | Item Limits                               | item_limits      | See Item Limits |
| `sub_types+0x6C` | u8                                        | has_class_skills | `1` when `class_skills` follows, on every block (client 3561). See Class Skill Block |
| `sub_types+0x6D` | Class Skill Block if has_class_skills = 1 | class_skills     | See Class Skill Block |

### Item Front (94 bytes)

| Offset  | Type   | Field              | Notes |
| ------- | ------ | ------------------ | ----- |
| `+0x00` | u32    | key                | Repeats the packed key of the offset row, enchant level included |
| `+0x04` | u8     | item_type          | Tooltip class (`EItemType`), see Header Values |
| `+0x05` | u8     | category           | Item classification |
| `+0x06` | u8     | grade              | `0` to `5`, the item name colour, see Header Values |
| `+0x07` | u8     | equip_type         | Equipment type; `0` on items that are not equipment. See Header Values |
| `+0x08` | u8     | is_weapon          | Follows from `equip_type`, like the bytes up to `enchant_fail_type`, see [Equip Type Bytes](#equip-type-bytes) |
| `+0x09` | u8     | is_sub_weapon      | |
| `+0x0A` | u8     | is_extractable     | |
| `+0x0B` | u8     | is_use_avatar_mesh | |
| `+0x0C` | u8     | range_type         | |
| `+0x0D` | u8     | is_two_handed      | |
| `+0x0E` | u8     | equip_slot         | Equipment slot, `__eEquipSlotNo`; `47` when the item goes in no slot (the slot count). See Header Values |
| `+0x0F` | u8     | enchant_fail_type  | `2` (60,289 base items), `0` (8,581) or `1` (1,343) on client 3464 |
| `+0x10` | u8[47] | extended_slots     | Further slots the item fills, the rest filled with `47`; see `equip_slot` in Header Values |
| `+0x3F` | u8     | item_material      | Sound class: the drag script (`dragmanager`) plays `audioPostEvent_SystemItem(_itemMaterial)` when an item is picked up; `0` on 50,189 base items |
| `+0x40` | i32    | weight             | Divide by 10,000 for LT |
| `+0x44` | u8     | stackable          | `1` when copies of the item share one inventory slot; see Header Values |
| `+0x45` | u8     | do_apply_directly  | `1` when the item takes effect on receipt instead of going into the inventory: the exchange dialog (`panel_dialog_simple_all`) skips the inventory space check when `isApplyDirectly()` is true. `1` in 10,027 base items on client 3464, among them 6,780 of the 6,862 items whose icon sits in `03_ETC/12_DoApplyDirectlyItem` |
| `+0x46` | u32    | expiration_minutes | `0` when the item does not expire; set in 4,580 base items |
| `+0x4A` | u8     | vested_type        | When the item binds: `0` never (34,516 base items), `1` when obtained (17,372), `2` when equipped (18,396) |
| `+0x4B` | u8     | family_bound       | `1` binds to the family, `0` to the character; set in 5,942 base items |
| `+0x4C` | u8     | for_trade          | `1` on trade goods that Trade Managers buy; 2,007 base items |
| `+0x4D` | u8     | trade_type         | Kind of trade good, only set with `for_trade`, see below |
| `+0x4E` | u64    | class_mask         | Classes that can use the item, bit `n` for class ID `n`. All-class items set most bits, so test single bits |
| `+0x56` | u64    | servant_kinds      | Servants that can use the item, bit `n` for `CppEnums.ServantKind` `n`. `0` on everything but servant gear. See `equip_slot` in Header Values |

### Item Limits (108 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | i32  | required_level         | Character level needed to use the item; `0` or `1` when there is none, above `1` in 3,734 base items. The tooltip reads it as `_minLevel` |
| `+0x04` | i32  | max_level              | Highest character level that can use the item; `0x7FFFFFFF` when there is none. The tooltip shows both levels (`PANEL_TOOLTIP_USEITEM_LIMIT`) when `isMaxLevelRestricted()` is true. Set on four base items on client 3464: HP and MP Potion (Beginner) `20`, Combat EXP Scroll (848) `61`, Deputy Token (65208) `99` |
| `+0x08` | u8   | life_exp_type          | Life skill of `life_min_level`, `CppEnums.LifeExperienceType` (`0` Gathering to `9` Sailing) |
| `+0x09` | i32  | life_min_level         | Life skill level needed to use the item; `0` when there is none (70,072 base items). The tooltip shows it with `PANEL_TOOLTIP_USELIMIT_LEVEL_VALUE` |
| `+0x0D` | i64  | buy_price              | What an NPC shop asks for the item, before the `price_option` of its [itemsubgroup.dbss](itemsubgroup_dbss.md#shop-prices) entry |
| `+0x15` | i64  | sell_price             | What an NPC shop pays for the item, before the same `price_option` |
| `+0x1D` | i64  | repair_price           | |
| `+0x25` | u16  | contents_event_type    | What using the item does, `CppEnums.ContentsEventType` (`6` ItemBox on 9,266 base items, `12` PetRegister, `22` Roulette, `25` SummonCharacter, `35` ConvertEnchantFailItemToCount); `171` when it does nothing (55,476). The Lua enum ends at `86`, but items store values up to `170` |
| `+0x27` | i64  | contents_event_param1  | First parameter of the contents event; on soul collectors (type `59`) the `characterstatic.dbss` `character_group` of the monsters it counts, see Soul Collectors |
| `+0x2F` | i64  | contents_event_param2  | Second parameter; on soul collectors the kill count, see Soul Collectors |
| `+0x37` | i64  | contents_event_param3  | Third parameter. Set in 391 base items (client 3561). An i32 in the older layouts |
| `+0x3F` | u8   | commerce_type          | Trade good category, `enCommerceType` in `panel_tooltip_item` (`1` Luxury Miscellaneous, `2` Luxury, `3` Grocery, `4` Medicine, `5` Military Supplies, `6` Object, `7` Cloth, `8` Seafood, `9` Raw Material): the trade market list opens on it and `getCalculateTradeItemPrice` takes it. `0` when none |
| `+0x40` | u16  | item_action_number     | `65535` when unused; `1` to `3` on 1,471 base items |
| `+0x42` | u8   | hide_from_note         | `1` drops the `UI_TOOLTIP_ITEM_SHIFTCLICK` line from the tooltip (`isHideFromNote()`) |
| `+0x43` | u8   | is_cash                | `1` in 10,061 base items; bdo-data-extractor calls it the Pearl Shop flag |
| `+0x44` | u8   | is_enchantable         | `1` when the item has blocks above level 0: true of all but 2 of the 9,521 base items that have them, and of no other (client 3561). See Fields Named From the 2016 Struct and the Game Code |
| `+0x45` | u8   | is_term                | `1` on three appearance change coupons with a time limit (17552, 18923, 18994) |
| `+0x46` | u8   | guild_stock_level      | `0` keeps the item out of the guild share storage (`getGuildStockLevel()` in `PaGlobal_Warehouse_All_GuildItemShareWareHouseFilter`); `1` to `6` on 789 base items |
| `+0x47` | u8   | dyeable                | `0`: the item cannot be dyed (45,780 base items on client 3464). `1` (24,433): it can, if it also has dye parts, which this file does not hold, see below |
| `+0x48` | u8   | is_target_alive        | `0` on the seven items used on a dead character: First Aid Kits and Tears of the Wind. The inventory filter tests `isItemTargetAlive()` |
| `+0x49` | u32  | character_id           | Character the item places or summons; `0` when none. See Placed or Summoned Character |
| `+0x4D` | u32  | repair_endurance_count | Max durability one Memory Fragment restores: the repair window (`panel_window_endurance_recovery_all`) reads `_repairEnduranceCount` for the Memory Fragment, five times as much when the window's cash item option is on (`_isUseCashItem`). `0` (61,900 base items), `1` (4,760), `2` (2,242), `5` (1,084), `10` (223), `50` (4) |
| `+0x51` | u32  | mental_card_key        | The knowledge card of the item, a [mentalcard.dbss](mentalcard_dbss.md) `entry_id`: 5,986 of the 6,042 keys set on client 3561 have a card, such as `Bluffs of the Rock Hawk` on the item of that name. `0` when none |
| `+0x55` | i64  | extraction_count       | Read by `getExtractionCount_s64`. Set in 18,691 base items (client 3561), `29` on 4,063 |
| `+0x5D` | i64  | cron_count             | Read by `getCronCount_s64`. Three times `extraction_count` in every base block (client 3561) |
| `+0x65` | u8   | personal_trade         | `1` when the item can be traded between players; 330 base items |
| `+0x66` | u16  | max_durability         | `32,767` for items without durability (51,959 base items); equipment mostly `100` or `120` |
| `+0x68` | u8   | is_client_use          | `1` in 181 base items, among them the enhanced Azerian, Talis, Rephla and Calis weapon and armour boxes (45833 to 45839) |
| `+0x69` | u8   | market_category        | Central Market category, LOC type 44 `str_id1`; `255` when the item is not listed (56,870 base items) |
| `+0x6A` | u8   | market_sub_category    | Subcategory, in the market's menu order; `255` when not listed |
| `+0x6B` | u8   | node_free_trade        | `1` on trade goods that need no node link: the tooltip names the production place without the link state and adds `PANEL_TOOLTIP_ITEM_NODEFREETRADE_DESC` to the description (`isNodeFreeTrade()`). 308 base items, among them fish 8358 to 8367 |

### Class Skill Block (variable: 16 bytes + lists)

Checked in the game code of client 1784: the flag before this block decides
whether it is in the file. The code writes `1` and the block, or `0` and
nothing, and the fields after it follow the flag directly. The code covers
Layout 29. That the block of Layouts 40 to 58 ends with `servant_entries` is my
reading of the lists that replaced the arrays of Layout 39. No block of clients
1784 and 3561 stores `0`.

| Offset               | Type                               | Field               | Notes |
| -------------------- | ---------------------------------- | ------------------- | ----- |
| `+0x00`              | u32                                | skill_key_1         | Skill a consumable casts, a [`skill.dbss`](skill_dbss.md) key; its `buff_ids` are the item's buffs; `0` when none |
| `+0x04`              | u32                                | skill_key_2         | Second skill, used by composite meals; `0` when none |
| `+0x08`              | u32                                | class_entry_count   | Entry count of `class_entries`. Set in 28,101 base items on client 3464, and every entry's class is one `class_mask` allows; 32 entries on armour for all classes |
| `+0x0C`              | Class Entry[class_entry_count]     | class_entries       | The item mesh key each class type wears, see Item Mesh Keys |
| `class_entries+0x00` | u32                                | servant_entry_count | Entry count of `servant_entries`. Set in 498 base items on client 3464: one entry in 330, two in 164, six in 4. 490 of them are `category` 9 or 11 (`eItemClassify_PearlGoods`, `eItemClassify_Vehicle`), mostly mount, wagon and ship gear |
| `class_entries+0x04` | Servant Entry[servant_entry_count] | servant_entries     | The item mesh key each servant kind wears, see Item Mesh Keys |

### Class Entry (5 bytes)

An entry of `class_entries`, the first list of the Class Skill Block.

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u8   | class_type    | A class `class_mask` allows, in every entry |
| `+0x01` | u32  | item_mesh_key | The mesh this class wears, the key of [`itemeffectchange.dbss`](itemeffectchange_dbss.md); see Item Mesh Keys |

### Servant Entry (5 bytes)

An entry of `servant_entries`, the second list of the Class Skill Block.

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u8   | servant_kind  | A `CppEnums.ServantKind` that `servant_kinds` allows, in every entry (client 3561) |
| `+0x01` | u32  | item_mesh_key | The mesh this servant wears, see Item Mesh Keys |

### Key Part (variable: 28 bytes + lists and texts)

| Offset                       | Type                            | Field                      | Notes |
| ---------------------------- | ------------------------------- | -------------------------- | ----- |
| `+0x00`                      | u16                             | special_event_type         | `0` in 70,716 of the 70,826 base items on client 3483, else `1` to `5`; see Class Array Field Matches |
| `+0x02`                      | u16                             | cron_key                   | The [cronenchant.bss](../bss/cronenchant_bss.md) category of the item's Caphras levels, `1` to `10`. `0` on 68,862 base items (client 3561). `getCronKey()` |
| `+0x04`                      | u32                             | item_improvement_key_count | Up to three entries. Set in 2,575 base items on client 3464 |
| `+0x08`                      | u32[item_improvement_key_count] | item_improvement_keys      | The [itemimprovement.dbss](itemimprovement_dbss.md) records that take the item as `input_id`, one `key` each: all 3,860 entries match (client 3561) |
| `item_improvement_keys+0x00` | u32                             | enchant_key                | With the block's level, the key of [enchantstaticstatus.dbss](enchantstaticstatus_dbss.md). `0` in 40,025 base items (client 3458), which have no enhancement data. Every level of an item stores the key of its base block (all 70,213 items on client 3464) |
| `item_improvement_keys+0x04` | str16                           | name_kr                    | Korean item name: u64 character count, then UTF-16LE text. Present in all 70,284 base blocks (client 3458) |
| `name_kr+0x00`               | str8                            | icon                       | Icon path, a length-prefixed ASCII string (byte length, a u32 that is always 0, then ASCII text, not null-terminated); see Resolving the Icon Path |

### Message Part (variable: 18 bytes + texts)

| Offset  | Type      | Field       | Notes |
| ------- | --------- | ----------- | ----- |
| `+0x00` | Icon Tail | icon_tail   | See Icon Tail |
| `+0x12` | str16[3]  | messages_kr | Three u64-prefixed UTF-16LE strings, all empty in 56,320 base items. The first is a script on pets (`PETSKILL_REGISTER();`, 8,065 items). The second is the Korean prompt a box shows before it is used, listing what it gives (10,832). The third is the Exchange Info of 110 items, mostly old trash loot, see After the Icon |

### Icon Tail (18 bytes)

Layout from bdo-data-extractor; it reads cleanly in all 70,284 base blocks
(client 3458). Offsets are relative to the end of the icon text.

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u8   | marketable           | `1` when the item can be listed on the Central Market; 13,071 base items |
| `+0x01` | u8   | karma_type           | `1` in 2,455 base items, such as the 7-day Valks weapons and outfits and the Suppressed boss weapons; see Field Names |
| `+0x02` | u8   | price_type           | Set on the currencies: Silver `0`, Pearl `2`, Loyalties `3`, Crow Coin `6`, Hardcore Coin `8`. `9` on every other item (client 3561) |
| `+0x03` | u8   | trade_price_type     | The currency of the item's trade price, a `price_type` value: `0` in 70,571 base items, `8` in 881, `6` in 448 (client 3561). `getTradePriceType()`. `isTradePrice()` is true for `6` |
| `+0x04` | u32  | unknown_04           | `0` in every base block |
| `+0x08` | u8   | servant_supply_type  | `2` in 71,622 base items, `1` in 272, `0` in 6 (client 3561) |
| `+0x09` | u32  | servant_supply_value | `0` in 71,621 base items, `240` in 114, `100` in 101, `4000` in 32 (client 3561) |
| `+0x0D` | u8   | family_inventory     | `2` when the item can be stored in the Family Inventory (1,106 base items), `0` when not |
| `+0x0E` | u8   | unknown_0e           | |
| `+0x0F` | u8   | season_item_type     | Which characters may use the item: `0` normal characters, `1` season characters, `2` every character, `3` hardcore characters; see After the Icon |
| `+0x10` | u8   | olympic_item_type    | `1` in 52,295 base items, `0` in 18,204, `2` in 1,401 (client 3561) |
| `+0x11` | u8   | unknown_11           | `0` in every base block |

### Price Part (variable: 206 bytes + entries)

| Offset  | Type                                   | Field                              | Notes |
| ------- | -------------------------------------- | ---------------------------------- | ----- |
| `+0x00` | Message Tail                           | message_tail                       | See Message Tail |
| `+0x5C` | i32[3]                                 | original_price_rates               | |
| `+0x68` | i32[3]                                 | price_rates                        | |
| `+0x74` | i64                                    | repair_time                        | |
| `+0x7C` | i64                                    | max_price                          | Central Market price limits: `base_price_for_item_market` plus 5% on 14,142 of the 15,649 base items with a base price (client 3561), see Market Prices |
| `+0x84` | i64                                    | min_price                          | The base price less 5% |
| `+0x8C` | i64                                    | maxest_price                       | The base price plus `maxest_percent_for_item_market` |
| `+0x94` | i64                                    | minest_price                       | The base price less `minest_percent_for_item_market` |
| `+0x9C` | i32                                    | maxest_percent_for_item_market     | |
| `+0xA0` | i32                                    | minest_percent_for_item_market     | |
| `+0xA4` | i64                                    | base_price_for_item_market         | |
| `+0xAC` | u16                                    | max_register_count_for_item_market | |
| `+0xAE` | i64                                    | sell_count_for_world_market        | `0` in 58,378 base items, `10` in 9,406, `100` in 1,926 (client 3561) |
| `+0xB6` | i64[2]                                 | add_buy_counts_for_world_market    | The sheet writes the pair in one cell (`1000;1000`). Set in 1,172 base items (client 3561), `10000, 5000` on 724 |
| `+0xC6` | u64                                    | jewel_need_item_count              | |
| `+0xCE` | Jewel Need Item[jewel_need_item_count] | jewel_need_items                   | Items needed to take the crystal out of its socket |

### Message Tail (92 bytes)

The fields after the third string of `messages_kr`, up to `life_restrict_type`, are also from
bdo-data-extractor. Offsets are relative to the end of the third string, the "after the third
string" offsets of the Notes and Field Names.

| Offset  | Type     | Field                               | Notes |
| ------- | -------- | ----------------------------------- | ----- |
| `+0x00` | i64      | max_register_count_for_world_market | `0x7FFFFFFFFFFFFFFF` in 57,380 base items, `1` in 9,054, `10` in 1,853 (client 3561). In game (2026-10-05) it is neither the listing limit nor the pre-order limit: Black Stone stores 1,000, but I can list 1,001 and more, and pre-order up to 5,000 |
| `+0x08` | u8       | unknown_08                          | |
| `+0x09` | u32      | enhancement_group                   | `enhancement_type × 1000` plus a family index in 70,268 base items, e.g. Kharazad necklace 21000 |
| `+0x0D` | u32      | enhancement_type                    | Enhancement system: `0` none, `1` ordinary weapons and armour, `13` ordinary accessories, `19` Sovereign weapons, `21` Kharazad, `23` Tuvala weapons and armour; the full list is in bdo-data-extractor. Also the `group` of the Ancient Anvil table, [guaranteeenchantss.dbss](guaranteeenchantss_dbss.md) |
| `+0x11` | u8       | is_removable                        | `0x11` after the end of the third string; `1` in 14,639 base items |
| `+0x12` | bytes[2] | unknown_12                          | The first byte is `1` in 8 base items, the second in 22,030 (client 3561) |
| `+0x14` | u8       | has_extraction_count                | `1` in 19,575 base items (client 3561): the 18,691 that set `extraction_count` in Item Limits, and 884 that do not |
| `+0x15` | u8       | unknown_15                          | `0` in every base block |
| `+0x16` | u8       | cron_enchant_control                | `0x16` after the third string; `1` in 1,716 base items |
| `+0x17` | u8       | unknown_17                          | |
| `+0x18` | u8       | is_notice_world_market              | `0x18` after the third string; `1` in 9,518 base items |
| `+0x19` | u8       | is_force_display_world_market       | `1` in 1,559 base items (client 3561) |
| `+0x1A` | u8       | is_unbreakable                      | `1` when the item has no durability, `max_durability` `32,767`. 53,468 base items (client 3561) |
| `+0x1B` | u8       | barter_type                         | `0x1B` after the third string; `1` in 123 base items |
| `+0x1C` | u8       | sell_at_once                        | `1` in 481 base items (client 3561) |
| `+0x1D` | u8       | impossible_copy                     | `1` in 51 base items (client 3561) |
| `+0x1E` | u8       | unknown_1e                          | `1` in 11,448 base items (client 3561) |
| `+0x1F` | u8       | unknown_1f                          | `1` in 81 base items (client 3561), see Flags Without a Name |
| `+0x20` | u8       | is_disposal_warehouse               | `1` in 10,437 base items (client 3561). `isDisposalWareHouse()` |
| `+0x21` | u8       | unknown_21                          | `1` in every base block |
| `+0x22` | u8       | is_dropable                         | `0x22` after the third string; `1` in 24,621 base items |
| `+0x23` | u8       | is_exchange_item                    | `0x23` after the third string; `1` in 108 base items |
| `+0x24` | u8       | is_navigation                       | `0x24` after the third string; `1` in 683 base items |
| `+0x25` | u8       | is_abandon                          | `1` in 25 base items (client 3561) |
| `+0x26` | u8       | is_notify_world                     | `1` in 650 base items (client 3561) |
| `+0x27` | bytes[2] | unknown_27                          | `0` in every base block |
| `+0x29` | u8       | life_equip_type                     | Kind of Life Skill gear, `0x29` after the end of the third string; `37` on every item that is not `item_type` 20. See After the Icon |
| `+0x2A` | u8       | life_restrict_type                  | Life skill tab the gear is for (`__ePlayerLifeStatType`); `15` when any tab can use it, and on every item that is not `item_type` 20 |
| `+0x2B` | u8[47]   | occupied_equip_types                | The equip types whose slots the item fills besides its own, up to three, the rest filled with `0x78` (`0x77` in Layout 57), the equip type count. `extended_slots` holds the slot of each. See Header Values, `equip_type` |
| `+0x5A` | u8       | is_dual_wield                       | `0` on every base block (client 3561) |
| `+0x5B` | u8       | item_access_level                   | `0x5B` after the third string: `0` (31,531 base items), `1` (20,747), `10` (12,390) or `99` (3,204) |

### Jewel Need Item (16 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u32  | item_id    | |
| `+0x04` | u32  | unknown_04 | |
| `+0x08` | i64  | count      | |

### Popup Part (variable: 36 bytes + entries)

| Offset  | Type                                       | Field                   | Notes |
| ------- | ------------------------------------------ | ----------------------- | ----- |
| `+0x00` | u8                                         | jewel_equip_type        | |
| `+0x01` | u8                                         | jewel_color_type        | |
| `+0x02` | i32                                        | jewel_demolition_rate   | |
| `+0x06` | u8                                         | collect_tool_type       | |
| `+0x07` | i64                                        | collect_time            | |
| `+0x0F` | i32                                        | drop_rate_by_kill       | `0` in every base block |
| `+0x13` | i16                                        | need_contribute         | |
| `+0x15` | u8                                         | is_sell_from_npc        | `1` in 2,502 base items (client 3561), all of them in a shop list of [itemsubgroup.dbss](itemsubgroup_dbss.md) |
| `+0x16` | u8                                         | avatar_type             | `0` in 153 base items, else `1` (client 3561): the sheet's `AvatarType` turned around, `0` for its `1` |
| `+0x17` | u8                                         | target_type             | |
| `+0x18` | u32                                        | quest_no                | `0` in every base block |
| `+0x1C` | i32                                        | destroy_probability     | `0` in every base block |
| `+0x20` | u32                                        | popup_result_item_count | |
| `+0x24` | Popup Result Item[popup_result_item_count] | popup_result_items      | |

### Popup Result Item (12 bytes)

| Offset  | Type | Field   | Notes |
| ------- | ---- | ------- | ----- |
| `+0x00` | i64  | count   | |
| `+0x08` | u32  | item_id | |

### Character Part (variable: 16 bytes + entries)

| Offset                    | Type                                   | Field                   | Notes |
| ------------------------- | -------------------------------------- | ----------------------- | ----- |
| `+0x00`                   | u64                                    | popup_result_buff_count | Entry count of `popup_result_buffs`. `0` in every base block |
| `+0x08`                   | u16[popup_result_buff_count]           | popup_result_buffs      | |
| `popup_result_buffs+0x00` | u64                                    | character_entry_count   | |
| `popup_result_buffs+0x08` | Character Entry[character_entry_count] | character_entries       | |

### Character Entry (8 bytes)

| Offset  | Type | Field        | Notes |
| ------- | ---- | ------------ | ----- |
| `+0x00` | u32  | character_id | A `characterstatic.dbss` key |
| `+0x04` | u32  | dialog_index | The dialog of the NPC the item is exchanged in, `getDialogIndexByIdx()`. `1` in 5,267 entries of client 3561, else `0` to `104` |

### Window Part (variable: 39 bytes + entries)

| Offset  | Type                          | Field                    | Notes |
| ------- | ----------------------------- | ------------------------ | ----- |
| `+0x00` | u16                           | set_option_key           | The item set, a [setoption.dbss](setoption_dbss.md) `set_key`, on all 519 base items that set it (client 3561). `0` when none |
| `+0x02` | bytes[7]                      | unknown_02               | `itemenchantbackend.dbss` `unknown_d8` |
| `+0x09` | u8                            | enchant_difficulty       | `0` none, `1` Easy, `2` Normal, `3` Hard, `4` NotExtractHard, see Enchant Difficulty in [`itemenchantbackend_dbss.md`](itemenchantbackend_dbss.md#enchant-difficulty) |
| `+0x0A` | u8                            | expiration_period_type   | |
| `+0x0B` | i32                           | expiration_period_param1 | |
| `+0x0F` | i64                           | expiration_period_param2 | |
| `+0x17` | i32                           | connect_ui               | The window the item opens when used, see Connect UI in [`itemenchantbackend_dbss.md`](itemenchantbackend_dbss.md#connect-ui) |
| `+0x1B` | u8                            | market_filter_1          | |
| `+0x1C` | u8                            | market_filter_2          | |
| `+0x1D` | i32                           | attack_type              | A bit mask of the sheet's `AttackType`, bit `n` for value `n`. `1` in every base block |
| `+0x21` | u8                            | item_properties          | |
| `+0x22` | u8                            | unknown_22               | `itemenchantbackend.dbss` `unknown_f8` |
| `+0x23` | u32                           | contents_group_key_count | Entry count, `1` in 61,431 base items, up to `8` (client 3561) |
| `+0x27` | u32[contents_group_key_count] | contents_group_keys      | Hashes of the sheet's `ContentsGroupKey` numbers. `0x6016CFF7` stands for `0` |

### Text Part (variable: 38 bytes + texts)

| Offset                | Type  | Field                 | Notes |
| --------------------- | ----- | --------------------- | ----- |
| `+0x00`               | u32   | item_wear_skill_type  | `9` when the item has no such skill (71,096 base items, client 3561), else `0` to `7` |
| `+0x04`               | u32   | item_wear_skill_value | `0` on the items without one, `100` on the others and `500` on five (client 3561) |
| `+0x08`               | u32   | drop_mesh_key         | `142` on item 720904, `0` on every other |
| `+0x0C`               | u16   | fairy_feed_key        | |
| `+0x0E`               | str16 | use_condition         | A condition script such as `!checkcompetition()` or `getlevel()>55;` |
| `use_condition+0x00`  | str8  | acquire_action        | `ITEM_BIC_HIT_1` and others; the `second_string` of the browser, see Block Strings |
| `acquire_action+0x00` | str16 | description_kr        | Korean item description |

### End Part (variable: 25 bytes + entries)

| Offset                   | Type                        | Field                          | Notes |
| ------------------------ | --------------------------- | ------------------------------ | ----- |
| `+0x00`                  | u32                         | cash_product_key_count         | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys              | The Pearl Shop products that hold the item, [cashproduct.dbss](cashproduct_dbss.md) `product_id` values: all 117,899 entries of the base blocks are one (client 3561) |
| `cash_product_keys+0x00` | u8                          | restore_type                   | |
| `cash_product_keys+0x01` | u32                         | equip_group_key_count          | Entry count. Set in 1,617 base items (client 3561) |
| `cash_product_keys+0x05` | u16[equip_group_key_count]  | equip_group_keys               | The [itemequipgroup.bss](../bss/itemequipgroup_bss.md) groups that list the item. The same groups as there on every base item (client 3561) |
| `equip_group_keys+0x00`  | bytes[10]                   | unknown_after_equip_group_keys | |
| `equip_group_keys+0x0A`  | u32                         | key                            | Repeats the packed key of Item Front |
| `equip_group_keys+0x0E`  | u16                         | crystal_group                  | The crystal's [jewelgroupstaticstatus.bss](../bss/jewelgroupstaticstatus_bss.md) group. `0xFFFF` on everything else and on every higher level. 481 base items hold a group on client 3473 (Ancient Spirit's Crystal - Viper `101`), each one a group of that file. The tooltip's Crystal Group line (`getJewelGroupNumber`, panel_tooltip_item.luac) |

### `itemenchantoffset.dbss`

| Offset              | Type              | Field        | Notes |
| ------------------- | ----------------- | ------------ | ----- |
| `+0x00`             | char[4]           | magic        | `PABR` (ASCII) |
| `+0x04`             | u32               | count        | Number of rows; observed 169,965 before 2026-09-27, 170,322 after |
| `+0x08`             | Offset Row[count] | rows         | `count` × 12-byte rows |
| `rows+0x00`         | String Table      | string_table | The PABR string table, here with no strings: its `string_count` is always zero |
| `string_table+0x00` | u32               | end_of_rows  | Equals `8 + count × 12`; observed 2,039,588 (2,043,872 after 2026-09-27) |
| `string_table+0x04` | u32               | zero         | Always zero |

The 12-byte trailer after the rows has the same shape as in
[fairyupgraderate.bss](../bss/fairyupgraderate_bss.md) and
[zodiacsignindex.bss](../bss/zodiacsignindex_bss.md).

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes |
| ------- | ---- | ----------- | ----- |
| `+0x00` | u32  | key         | Packed item ID and enchant level, see Key Packing |
| `+0x04` | u32  | data_offset | Byte offset of the block in `itemenchant.dbss` |
| `+0x08` | u32  | data_size   | Block length in bytes |

Rows are contiguous: `data_offset + data_size` of one row equals the next row's
`data_offset`.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0` in observed data |
| `+0x04` | pstr[string_count] | strings      | PABR string-table entries |

## Layout 57

Clients 3435 to 3537 have 46 equipment slots and a u16 `character_id`.
`equip_slot` is `46` for an item that goes in no slot. A Character Entry is two u16.

### Item Front (93 bytes)

| Offset  | Type   | Field              | Notes |
| ------- | ------ | ------------------ | ----- |
| `+0x00` | u32    | key                | |
| `+0x04` | u8     | item_type          | |
| `+0x05` | u8     | category           | |
| `+0x06` | u8     | grade              | |
| `+0x07` | u8     | equip_type         | |
| `+0x08` | u8     | is_weapon          | |
| `+0x09` | u8     | is_sub_weapon      | |
| `+0x0A` | u8     | is_extractable     | |
| `+0x0B` | u8     | is_use_avatar_mesh | |
| `+0x0C` | u8     | range_type         | |
| `+0x0D` | u8     | is_two_handed      | |
| `+0x0E` | u8     | equip_slot         | |
| `+0x0F` | u8     | enchant_fail_type  | |
| `+0x10` | u8[46] | extended_slots     | |
| `+0x3E` | u8     | item_material      | |
| `+0x3F` | i32    | weight             | |
| `+0x43` | u8     | stackable          | |
| `+0x44` | u8     | do_apply_directly  | |
| `+0x45` | u32    | expiration_minutes | |
| `+0x49` | u8     | vested_type        | |
| `+0x4A` | u8     | family_bound       | |
| `+0x4B` | u8     | for_trade          | |
| `+0x4C` | u8     | trade_type         | |
| `+0x4D` | u64    | class_mask         | |
| `+0x55` | u64    | servant_kinds      | |

### Item Limits (106 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | i32  | required_level         | |
| `+0x04` | i32  | max_level              | |
| `+0x08` | u8   | life_exp_type          | |
| `+0x09` | i32  | life_min_level         | |
| `+0x0D` | i64  | buy_price              | |
| `+0x15` | i64  | sell_price             | |
| `+0x1D` | i64  | repair_price           | |
| `+0x25` | u16  | contents_event_type    | |
| `+0x27` | i64  | contents_event_param1  | |
| `+0x2F` | i64  | contents_event_param2  | |
| `+0x37` | i64  | contents_event_param3  | |
| `+0x3F` | u8   | commerce_type          | |
| `+0x40` | u16  | item_action_number     | |
| `+0x42` | u8   | hide_from_note         | |
| `+0x43` | u8   | is_cash                | |
| `+0x44` | u8   | is_enchantable         | |
| `+0x45` | u8   | is_term                | |
| `+0x46` | u8   | guild_stock_level      | |
| `+0x47` | u8   | dyeable                | |
| `+0x48` | u8   | is_target_alive        | |
| `+0x49` | u16  | character_id           | |
| `+0x4B` | u32  | repair_endurance_count | |
| `+0x4F` | u32  | mental_card_key        | |
| `+0x53` | i64  | extraction_count       | |
| `+0x5B` | i64  | cron_count             | |
| `+0x63` | u8   | personal_trade         | |
| `+0x64` | u16  | max_durability         | |
| `+0x66` | u8   | is_client_use          | |
| `+0x67` | u8   | market_category        | |
| `+0x68` | u8   | market_sub_category    | |
| `+0x69` | u8   | node_free_trade        | |

### Message Tail (91 bytes)

| Offset  | Type     | Field                               | Notes |
| ------- | -------- | ----------------------------------- | ----- |
| `+0x00` | i64      | max_register_count_for_world_market | |
| `+0x08` | u8       | unknown_08                          | |
| `+0x09` | u32      | enhancement_group                   | |
| `+0x0D` | u32      | enhancement_type                    | |
| `+0x11` | u8       | is_removable                        | |
| `+0x12` | bytes[2] | unknown_12                          | |
| `+0x14` | u8       | has_extraction_count                | |
| `+0x15` | u8       | unknown_15                          | |
| `+0x16` | u8       | cron_enchant_control                | |
| `+0x17` | u8       | unknown_17                          | |
| `+0x18` | u8       | is_notice_world_market              | |
| `+0x19` | u8       | is_force_display_world_market       | |
| `+0x1A` | u8       | is_unbreakable                      | |
| `+0x1B` | u8       | barter_type                         | |
| `+0x1C` | u8       | sell_at_once                        | |
| `+0x1D` | u8       | impossible_copy                     | |
| `+0x1E` | u8       | unknown_1e                          | |
| `+0x1F` | u8       | unknown_1f                          | |
| `+0x20` | u8       | is_disposal_warehouse               | |
| `+0x21` | u8       | unknown_21                          | |
| `+0x22` | u8       | is_dropable                         | |
| `+0x23` | u8       | is_exchange_item                    | |
| `+0x24` | u8       | is_navigation                       | |
| `+0x25` | u8       | is_abandon                          | |
| `+0x26` | u8       | is_notify_world                     | |
| `+0x27` | bytes[2] | unknown_27                          | |
| `+0x29` | u8       | life_equip_type                     | |
| `+0x2A` | u8       | life_restrict_type                  | |
| `+0x2B` | u8[46]   | occupied_equip_types                | |
| `+0x59` | u8       | is_dual_wield                       | |
| `+0x5A` | u8       | item_access_level                   | |

### Character Entry (4 bytes)

| Offset  | Type | Field        | Notes |
| ------- | ---- | ------------ | ----- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u16  | dialog_index | |

## Layout 56

Three more bytes follow `life_equip_type`. On client 3426 no block has
`item_type` 20, and `life_equip_type` is `36` in all of them, where Layout 57
stores `37` on every item that is not Life Skill gear.

### Message Tail (94 bytes)

| Offset  | Type     | Field                               | Notes |
| ------- | -------- | ----------------------------------- | ----- |
| `+0x00` | i64      | max_register_count_for_world_market | |
| `+0x08` | u8       | unknown_08                          | |
| `+0x09` | u32      | enhancement_group                   | |
| `+0x0D` | u32      | enhancement_type                    | |
| `+0x11` | u8       | is_removable                        | |
| `+0x12` | bytes[2] | unknown_12                          | |
| `+0x14` | u8       | has_extraction_count                | |
| `+0x15` | u8       | unknown_15                          | |
| `+0x16` | u8       | cron_enchant_control                | |
| `+0x17` | u8       | unknown_17                          | |
| `+0x18` | u8       | is_notice_world_market              | |
| `+0x19` | u8       | is_force_display_world_market       | |
| `+0x1A` | u8       | is_unbreakable                      | |
| `+0x1B` | u8       | barter_type                         | |
| `+0x1C` | u8       | sell_at_once                        | |
| `+0x1D` | u8       | impossible_copy                     | |
| `+0x1E` | u8       | unknown_1e                          | |
| `+0x1F` | u8       | unknown_1f                          | |
| `+0x20` | u8       | is_disposal_warehouse               | |
| `+0x21` | u8       | unknown_21                          | |
| `+0x22` | u8       | is_dropable                         | |
| `+0x23` | u8       | is_exchange_item                    | |
| `+0x24` | u8       | is_navigation                       | |
| `+0x25` | u8       | is_abandon                          | |
| `+0x26` | u8       | is_notify_world                     | |
| `+0x27` | bytes[2] | unknown_27                          | |
| `+0x29` | u8       | life_equip_type                     | |
| `+0x2A` | bytes[3] | unknown_after_life_equip_type       | |
| `+0x2D` | u8       | life_restrict_type                  | |
| `+0x2E` | u8[46]   | occupied_equip_types                | |
| `+0x5C` | u8       | is_dual_wield                       | |
| `+0x5D` | u8       | item_access_level                   | |

## Layout 55

The block has no Life Skill gear fields.

### Message Tail (89 bytes)

| Offset  | Type     | Field                               | Notes |
| ------- | -------- | ----------------------------------- | ----- |
| `+0x00` | i64      | max_register_count_for_world_market | |
| `+0x08` | u8       | unknown_08                          | |
| `+0x09` | u32      | enhancement_group                   | |
| `+0x0D` | u32      | enhancement_type                    | |
| `+0x11` | u8       | is_removable                        | |
| `+0x12` | bytes[2] | unknown_12                          | |
| `+0x14` | u8       | has_extraction_count                | |
| `+0x15` | u8       | unknown_15                          | |
| `+0x16` | u8       | cron_enchant_control                | |
| `+0x17` | u8       | unknown_17                          | |
| `+0x18` | u8       | is_notice_world_market              | |
| `+0x19` | u8       | is_force_display_world_market       | |
| `+0x1A` | u8       | is_unbreakable                      | |
| `+0x1B` | u8       | barter_type                         | |
| `+0x1C` | u8       | sell_at_once                        | |
| `+0x1D` | u8       | impossible_copy                     | |
| `+0x1E` | u8       | unknown_1e                          | |
| `+0x1F` | u8       | unknown_1f                          | |
| `+0x20` | u8       | is_disposal_warehouse               | |
| `+0x21` | u8       | unknown_21                          | |
| `+0x22` | u8       | is_dropable                         | |
| `+0x23` | u8       | is_exchange_item                    | |
| `+0x24` | u8       | is_navigation                       | |
| `+0x25` | u8       | is_abandon                          | |
| `+0x26` | u8       | is_notify_world                     | |
| `+0x27` | bytes[2] | unknown_27                          | |
| `+0x29` | u8[46]   | occupied_equip_types                | |
| `+0x57` | u8       | is_dual_wield                       | |
| `+0x58` | u8       | item_access_level                   | |

## Layout 54

`cron_enchant_control`, `barter_type`, `is_navigation` and `is_exchange_item` sit
in other parts, and `is_dropable` after the slot list of the Message Tail. Client
3412 moved them to where Layout 55 has them. The `unknown_old_*` fields of this and
the older layouts are fields of Layout 30, which has the evidence.

### Message Tail (70 bytes)

| Offset  | Type     | Field                               | Notes |
| ------- | -------- | ----------------------------------- | ----- |
| `+0x00` | i64      | max_register_count_for_world_market | |
| `+0x08` | u8       | unknown_08                          | |
| `+0x09` | u32      | enhancement_group                   | |
| `+0x0D` | u32      | enhancement_type                    | |
| `+0x11` | u8       | is_removable                        | |
| `+0x12` | bytes[2] | unknown_12                          | |
| `+0x14` | u8[46]   | occupied_equip_types                | |
| `+0x42` | u8       | is_dual_wield                       | |
| `+0x43` | u8       | is_dropable                         | |
| `+0x44` | u8       | can_buy_from_trade_npc              | |
| `+0x45` | u8       | item_access_level                   | |

### Popup Part (variable: 40 bytes + entries)

| Offset  | Type                                       | Field                   | Notes |
| ------- | ------------------------------------------ | ----------------------- | ----- |
| `+0x00` | u8                                         | jewel_equip_type        | |
| `+0x01` | u8                                         | jewel_color_type        | |
| `+0x02` | i32                                        | jewel_demolition_rate   | |
| `+0x06` | u8                                         | collect_tool_type       | |
| `+0x07` | i64                                        | collect_time            | |
| `+0x0F` | i32                                        | drop_rate_by_kill       | |
| `+0x13` | u8                                         | is_navigation           | |
| `+0x14` | i16                                        | need_contribute         | |
| `+0x16` | u8                                         | is_abandon              | The Layout 30 value on the shared items of the sample |
| `+0x17` | u8                                         | is_sell_from_npc        | |
| `+0x18` | u8                                         | is_notify_world         | The Layout 30 value on the shared items of the sample |
| `+0x19` | u8                                         | avatar_type             | |
| `+0x1A` | u8                                         | target_type             | |
| `+0x1B` | u32                                        | quest_no                | |
| `+0x1F` | i32                                        | destroy_probability     | |
| `+0x23` | u8                                         | is_exchange_item        | |
| `+0x24` | u32                                        | popup_result_item_count | |
| `+0x28` | Popup Result Item[popup_result_item_count] | popup_result_items      | |

### Window Part (variable: 45 bytes + entries)

| Offset  | Type                          | Field                       | Notes |
| ------- | ----------------------------- | --------------------------- | ----- |
| `+0x00` | u8                            | is_remove_hide_exchange_npc | `0` in every sampled block |
| `+0x01` | u16                           | set_option_key              | |
| `+0x03` | u8                            | is_alchemy_key_item         | |
| `+0x04` | u16                           | alchemy_material_no         | |
| `+0x06` | u16                           | alchemy_material_quality    | |
| `+0x08` | u8                            | is_manufacture_item         | |
| `+0x09` | bytes[3]                      | unknown_09                  | |
| `+0x0C` | u8                            | enchant_difficulty          | |
| `+0x0D` | u8                            | has_extraction_count        | |
| `+0x0E` | u8                            | is_disposal_warehouse       | |
| `+0x0F` | u8                            | expiration_period_type      | |
| `+0x10` | i32                           | expiration_period_param1    | |
| `+0x14` | i64                           | expiration_period_param2    | |
| `+0x1C` | i32                           | connect_ui                  | |
| `+0x20` | u8                            | market_filter_1             | |
| `+0x21` | u8                            | market_filter_2             | |
| `+0x22` | i32                           | attack_type                 | |
| `+0x26` | u8                            | item_properties             | |
| `+0x27` | bytes[2]                      | unknown_22                  | |
| `+0x29` | u32                           | contents_group_key_count    | |
| `+0x2D` | u32[contents_group_key_count] | contents_group_keys         | |

### Text Part (variable: 39 bytes + texts)

| Offset                | Type  | Field                 | Notes |
| --------------------- | ----- | --------------------- | ----- |
| `+0x00`               | u8    | cron_enchant_control  | |
| `+0x01`               | u32   | item_wear_skill_type  | |
| `+0x05`               | u32   | item_wear_skill_value | |
| `+0x09`               | u32   | drop_mesh_key         | |
| `+0x0D`               | u16   | fairy_feed_key        | |
| `+0x0F`               | str16 | use_condition         | |
| `use_condition+0x00`  | str8  | acquire_action        | |
| `acquire_action+0x00` | str16 | description_kr        | |

### End Part (variable: 31 bytes + entries)

| Offset                   | Type                        | Field                          | Notes |
| ------------------------ | --------------------------- | ------------------------------ | ----- |
| `+0x00`                  | u32                         | cash_product_key_count         | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys              | |
| `cash_product_keys+0x00` | u8                          | is_unbreakable                 | Layout 30 Tail `is_unbreakable` |
| `cash_product_keys+0x01` | u8                          | barter_type                    | |
| `cash_product_keys+0x02` | u8                          | sell_at_once                   | Layout 30 Tail `sell_at_once` |
| `cash_product_keys+0x03` | u8                          | restore_type                   | |
| `cash_product_keys+0x04` | u8                          | impossible_copy                | Layout 30 Tail `impossible_copy` |
| `cash_product_keys+0x05` | u32                         | equip_group_key_count          | |
| `cash_product_keys+0x09` | u16[equip_group_key_count]  | equip_group_keys               | |
| `equip_group_keys+0x00`  | bytes[11]                   | unknown_after_equip_group_keys | |
| `equip_group_keys+0x0B`  | u8                          | unknown_equip_group_keys_0b    | Message Tail `+0x1E` in Layout 57 |
| `equip_group_keys+0x0C`  | u32                         | key                            | |
| `equip_group_keys+0x10`  | u16                         | crystal_group                  | |

## Layout 53

The last two bytes of the block are Message Tail `+0x12` in Layout 54.

### Message Tail (68 bytes)

| Offset  | Type   | Field                               | Notes |
| ------- | ------ | ----------------------------------- | ----- |
| `+0x00` | i64    | max_register_count_for_world_market | |
| `+0x08` | u8     | unknown_08                          | |
| `+0x09` | u32    | enhancement_group                   | |
| `+0x0D` | u32    | enhancement_type                    | |
| `+0x11` | u8     | is_removable                        | |
| `+0x12` | u8[46] | occupied_equip_types                | |
| `+0x40` | u8     | is_dual_wield                       | |
| `+0x41` | u8     | is_dropable                         | |
| `+0x42` | u8     | can_buy_from_trade_npc              | |
| `+0x43` | u8     | item_access_level                   | |

### End Part (variable: 33 bytes + entries)

| Offset                   | Type                        | Field                          | Notes |
| ------------------------ | --------------------------- | ------------------------------ | ----- |
| `+0x00`                  | u32                         | cash_product_key_count         | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys              | |
| `cash_product_keys+0x00` | u8                          | is_unbreakable                 | |
| `cash_product_keys+0x01` | u8                          | barter_type                    | |
| `cash_product_keys+0x02` | u8                          | sell_at_once                   | |
| `cash_product_keys+0x03` | u8                          | restore_type                   | |
| `cash_product_keys+0x04` | u8                          | impossible_copy                | |
| `cash_product_keys+0x05` | u32                         | equip_group_key_count          | |
| `cash_product_keys+0x09` | u16[equip_group_key_count]  | equip_group_keys               | |
| `equip_group_keys+0x00`  | bytes[11]                   | unknown_after_equip_group_keys | |
| `equip_group_keys+0x0B`  | u8                          | unknown_equip_group_keys_0b    | |
| `equip_group_keys+0x0C`  | u32                         | key                            | |
| `equip_group_keys+0x10`  | u16                         | crystal_group                  | |
| `equip_group_keys+0x12`  | bytes[2]                    | unknown_equip_group_keys_12    | |

## Layout 52

`is_removable` sits after the slot list, and one more byte follows the prices.

### Price Part (variable: 183 bytes + entries)

| Offset  | Type                                   | Field                              | Notes |
| ------- | -------------------------------------- | ---------------------------------- | ----- |
| `+0x00` | Message Tail                           | message_tail                       | |
| `+0x44` | i32[3]                                 | original_price_rates               | |
| `+0x50` | i32[3]                                 | price_rates                        | |
| `+0x5C` | i64                                    | repair_time                        | |
| `+0x64` | i64                                    | max_price                          | |
| `+0x6C` | i64                                    | min_price                          | |
| `+0x74` | i64                                    | maxest_price                       | |
| `+0x7C` | i64                                    | minest_price                       | |
| `+0x84` | i32                                    | maxest_percent_for_item_market     | |
| `+0x88` | i32                                    | minest_percent_for_item_market     | |
| `+0x8C` | i64                                    | base_price_for_item_market         | |
| `+0x94` | u16                                    | max_register_count_for_item_market | |
| `+0x96` | i64                                    | sell_count_for_world_market        | |
| `+0x9E` | i64[2]                                 | add_buy_counts_for_world_market    | |
| `+0xAE` | u8                                     | do_logging                         | The Layout 30 value on all 2,245 shared items of the sample (client 2142) |
| `+0xAF` | u64                                    | jewel_need_item_count              | |
| `+0xB7` | Jewel Need Item[jewel_need_item_count] | jewel_need_items                   | |

### Message Tail (68 bytes)

| Offset  | Type   | Field                               | Notes |
| ------- | ------ | ----------------------------------- | ----- |
| `+0x00` | i64    | max_register_count_for_world_market | |
| `+0x08` | u8     | unknown_08                          | |
| `+0x09` | u32    | enhancement_group                   | |
| `+0x0D` | u32    | enhancement_type                    | |
| `+0x11` | u8[46] | occupied_equip_types                | |
| `+0x3F` | u8     | is_dual_wield                       | |
| `+0x40` | u8     | is_dropable                         | |
| `+0x41` | u8     | can_buy_from_trade_npc              | |
| `+0x42` | u8     | is_removable                        | |
| `+0x43` | u8     | item_access_level                   | |

## Layout 51

The item mesh keys are u16.

### Class Entry (3 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u8   | class_type    | |
| `+0x01` | u16  | item_mesh_key | |

### Servant Entry (3 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u8   | servant_kind  | |
| `+0x01` | u16  | item_mesh_key | |

## Layout 50

The three contents event parameters are i32.

### Item Limits (94 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | i32  | required_level         | |
| `+0x04` | i32  | max_level              | |
| `+0x08` | u8   | life_exp_type          | |
| `+0x09` | i32  | life_min_level         | |
| `+0x0D` | i64  | buy_price              | |
| `+0x15` | i64  | sell_price             | |
| `+0x1D` | i64  | repair_price           | |
| `+0x25` | u16  | contents_event_type    | |
| `+0x27` | i32  | contents_event_param1  | |
| `+0x2B` | i32  | contents_event_param2  | |
| `+0x2F` | i32  | contents_event_param3  | |
| `+0x33` | u8   | commerce_type          | |
| `+0x34` | u16  | item_action_number     | |
| `+0x36` | u8   | hide_from_note         | |
| `+0x37` | u8   | is_cash                | |
| `+0x38` | u8   | is_enchantable         | |
| `+0x39` | u8   | is_term                | |
| `+0x3A` | u8   | guild_stock_level      | |
| `+0x3B` | u8   | dyeable                | |
| `+0x3C` | u8   | is_target_alive        | |
| `+0x3D` | u16  | character_id           | |
| `+0x3F` | u32  | repair_endurance_count | |
| `+0x43` | u32  | mental_card_key        | |
| `+0x47` | i64  | extraction_count       | |
| `+0x4F` | i64  | cron_count             | |
| `+0x57` | u8   | personal_trade         | |
| `+0x58` | u16  | max_durability         | |
| `+0x5A` | u8   | is_client_use          | |
| `+0x5B` | u8   | market_category        | |
| `+0x5C` | u8   | market_sub_category    | |
| `+0x5D` | u8   | node_free_trade        | |

## Layout 49

One byte, `sub_type`, sits in the place of the counted `sub_types`.

### Item Head (variable: 189 bytes + counted bytes and class skills)

| Offset  | Type                                      | Field            | Notes |
| ------- | ----------------------------------------- | ---------------- | ----- |
| `+0x00` | Item Front                                | item_front       | |
| `+0x5D` | u8                                        | sub_type         | One value where Layout 50 has counted bytes |
| `+0x5E` | Item Limits                               | item_limits      | |
| `+0xBC` | u8                                        | has_class_skills | |
| `+0xBD` | Class Skill Block if has_class_skills = 1 | class_skills     | |

## Layout 48

The popup result items have a u64 count and 16 bytes each.

### Popup Part (variable: 44 bytes + entries)

| Offset  | Type                                       | Field                   | Notes |
| ------- | ------------------------------------------ | ----------------------- | ----- |
| `+0x00` | u8                                         | jewel_equip_type        | |
| `+0x01` | u8                                         | jewel_color_type        | |
| `+0x02` | i32                                        | jewel_demolition_rate   | |
| `+0x06` | u8                                         | collect_tool_type       | |
| `+0x07` | i64                                        | collect_time            | |
| `+0x0F` | i32                                        | drop_rate_by_kill       | |
| `+0x13` | u8                                         | is_navigation           | |
| `+0x14` | i16                                        | need_contribute         | |
| `+0x16` | u8                                         | is_abandon              | |
| `+0x17` | u8                                         | is_sell_from_npc        | |
| `+0x18` | u8                                         | is_notify_world         | |
| `+0x19` | u8                                         | avatar_type             | |
| `+0x1A` | u8                                         | target_type             | |
| `+0x1B` | u32                                        | quest_no                | |
| `+0x1F` | i32                                        | destroy_probability     | |
| `+0x23` | u8                                         | is_exchange_item        | |
| `+0x24` | u64                                        | popup_result_item_count | |
| `+0x2C` | Popup Result Item[popup_result_item_count] | popup_result_items      | |

### Popup Result Item (16 bytes)

| Offset  | Type     | Field      | Notes |
| ------- | -------- | ---------- | ----- |
| `+0x00` | i64      | count      | |
| `+0x08` | u32      | item_id    | |
| `+0x0C` | bytes[4] | unknown_0c | Set in some entries and different on every client, so it looks like memory the writer did not clear |

## Layout 47

Icon Tail has no `unknown_0e`, which puts `season_item_type` a byte earlier.

### Icon Tail (17 bytes)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u8   | marketable           | |
| `+0x01` | u8   | karma_type           | |
| `+0x02` | u8   | price_type           | |
| `+0x03` | u8   | trade_price_type     | |
| `+0x04` | u32  | unknown_04           | |
| `+0x08` | u8   | servant_supply_type  | |
| `+0x09` | u32  | servant_supply_value | |
| `+0x0D` | u8   | family_inventory     | |
| `+0x0E` | u8   | season_item_type     | |
| `+0x0F` | u8   | olympic_item_type    | |
| `+0x10` | u8   | unknown_11           | |

## Layout 46

`item_properties` of Window Part is a u32, and `limit_damage_siege_object` follows it.

### Window Part (variable: 47 bytes + entries)

| Offset  | Type                          | Field                       | Notes |
| ------- | ----------------------------- | --------------------------- | ----- |
| `+0x00` | u8                            | is_remove_hide_exchange_npc | |
| `+0x01` | u16                           | set_option_key              | |
| `+0x03` | u8                            | is_alchemy_key_item         | |
| `+0x04` | u16                           | alchemy_material_no         | |
| `+0x06` | u16                           | alchemy_material_quality    | |
| `+0x08` | u8                            | is_manufacture_item         | |
| `+0x09` | bytes[3]                      | unknown_09                  | |
| `+0x0C` | u8                            | enchant_difficulty          | |
| `+0x0D` | u8                            | has_extraction_count        | |
| `+0x0E` | u8                            | is_disposal_warehouse       | |
| `+0x0F` | u8                            | expiration_period_type      | |
| `+0x10` | i32                           | expiration_period_param1    | |
| `+0x14` | i64                           | expiration_period_param2    | |
| `+0x1C` | i32                           | connect_ui                  | |
| `+0x20` | u8                            | market_filter_1             | |
| `+0x21` | u8                            | market_filter_2             | |
| `+0x22` | i32                           | attack_type                 | |
| `+0x26` | u32                           | item_properties             | |
| `+0x2A` | u8                            | limit_damage_siege_object   | |
| `+0x2B` | u32                           | contents_group_key_count    | |
| `+0x2F` | u32[contents_group_key_count] | contents_group_keys         | |

## Layout 45

The block has 45 equipment slots, and `45` for no slot.

### Item Front (92 bytes)

| Offset  | Type   | Field              | Notes |
| ------- | ------ | ------------------ | ----- |
| `+0x00` | u32    | key                | |
| `+0x04` | u8     | item_type          | |
| `+0x05` | u8     | category           | |
| `+0x06` | u8     | grade              | |
| `+0x07` | u8     | equip_type         | |
| `+0x08` | u8     | is_weapon          | |
| `+0x09` | u8     | is_sub_weapon      | |
| `+0x0A` | u8     | is_extractable     | |
| `+0x0B` | u8     | is_use_avatar_mesh | |
| `+0x0C` | u8     | range_type         | |
| `+0x0D` | u8     | is_two_handed      | |
| `+0x0E` | u8     | equip_slot         | |
| `+0x0F` | u8     | enchant_fail_type  | |
| `+0x10` | u8[45] | extended_slots     | |
| `+0x3D` | u8     | item_material      | |
| `+0x3E` | i32    | weight             | |
| `+0x42` | u8     | stackable          | |
| `+0x43` | u8     | do_apply_directly  | |
| `+0x44` | u32    | expiration_minutes | |
| `+0x48` | u8     | vested_type        | |
| `+0x49` | u8     | family_bound       | |
| `+0x4A` | u8     | for_trade          | |
| `+0x4B` | u8     | trade_type         | |
| `+0x4C` | u64    | class_mask         | |
| `+0x54` | u64    | servant_kinds      | |

### Message Tail (67 bytes)

| Offset  | Type   | Field                               | Notes |
| ------- | ------ | ----------------------------------- | ----- |
| `+0x00` | i64    | max_register_count_for_world_market | |
| `+0x08` | u8     | unknown_08                          | |
| `+0x09` | u32    | enhancement_group                   | |
| `+0x0D` | u32    | enhancement_type                    | |
| `+0x11` | u8[45] | occupied_equip_types                | |
| `+0x3E` | u8     | is_dual_wield                       | |
| `+0x3F` | u8     | is_dropable                         | |
| `+0x40` | u8     | can_buy_from_trade_npc              | |
| `+0x41` | u8     | is_removable                        | |
| `+0x42` | u8     | item_access_level                   | |

## Layout 44

`enchant_fail_type` is stored a second time, `3` in every sampled block.
`enhancement_group` and `enhancement_type` are `0` in every sampled block.

### End Part (variable: 34 bytes + entries)

| Offset                   | Type                        | Field                          | Notes |
| ------------------------ | --------------------------- | ------------------------------ | ----- |
| `+0x00`                  | u32                         | cash_product_key_count         | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys              | |
| `cash_product_keys+0x00` | u8                          | is_unbreakable                 | |
| `cash_product_keys+0x01` | u8                          | barter_type                    | |
| `cash_product_keys+0x02` | u8                          | sell_at_once                   | |
| `cash_product_keys+0x03` | u8                          | random_option_type             | |
| `cash_product_keys+0x04` | u8                          | restore_type                   | |
| `cash_product_keys+0x05` | u8                          | impossible_copy                | |
| `cash_product_keys+0x06` | u32                         | equip_group_key_count          | |
| `cash_product_keys+0x0A` | u16[equip_group_key_count]  | equip_group_keys               | |
| `equip_group_keys+0x00`  | bytes[11]                   | unknown_after_equip_group_keys | |
| `equip_group_keys+0x0B`  | u8                          | unknown_equip_group_keys_0b    | |
| `equip_group_keys+0x0C`  | u32                         | key                            | |
| `equip_group_keys+0x10`  | u16                         | crystal_group                  | |
| `equip_group_keys+0x12`  | bytes[2]                    | unknown_equip_group_keys_12    | |

## Layout 43

The block has no `enhancement_group` and `enhancement_type`.

### Message Tail (59 bytes)

| Offset  | Type   | Field                               | Notes |
| ------- | ------ | ----------------------------------- | ----- |
| `+0x00` | i64    | max_register_count_for_world_market | |
| `+0x08` | u8     | unknown_08                          | |
| `+0x09` | u8[45] | occupied_equip_types                | |
| `+0x36` | u8     | is_dual_wield                       | |
| `+0x37` | u8     | is_dropable                         | |
| `+0x38` | u8     | can_buy_from_trade_npc              | |
| `+0x39` | u8     | is_removable                        | |
| `+0x3A` | u8     | item_access_level                   | |

## Layout 42

The block has 34 equipment slots, and `34` for no slot.

### Item Front (81 bytes)

| Offset  | Type   | Field              | Notes |
| ------- | ------ | ------------------ | ----- |
| `+0x00` | u32    | key                | |
| `+0x04` | u8     | item_type          | |
| `+0x05` | u8     | category           | |
| `+0x06` | u8     | grade              | |
| `+0x07` | u8     | equip_type         | |
| `+0x08` | u8     | is_weapon          | |
| `+0x09` | u8     | is_sub_weapon      | |
| `+0x0A` | u8     | is_extractable     | |
| `+0x0B` | u8     | is_use_avatar_mesh | |
| `+0x0C` | u8     | range_type         | |
| `+0x0D` | u8     | is_two_handed      | |
| `+0x0E` | u8     | equip_slot         | |
| `+0x0F` | u8     | enchant_fail_type  | |
| `+0x10` | u8[34] | extended_slots     | |
| `+0x32` | u8     | item_material      | |
| `+0x33` | i32    | weight             | |
| `+0x37` | u8     | stackable          | |
| `+0x38` | u8     | do_apply_directly  | |
| `+0x39` | u32    | expiration_minutes | |
| `+0x3D` | u8     | vested_type        | |
| `+0x3E` | u8     | family_bound       | |
| `+0x3F` | u8     | for_trade          | |
| `+0x40` | u8     | trade_type         | |
| `+0x41` | u64    | class_mask         | |
| `+0x49` | u64    | servant_kinds      | |

### Message Tail (48 bytes)

| Offset  | Type   | Field                               | Notes |
| ------- | ------ | ----------------------------------- | ----- |
| `+0x00` | i64    | max_register_count_for_world_market | |
| `+0x08` | u8     | unknown_08                          | |
| `+0x09` | u8[34] | occupied_equip_types                | |
| `+0x2B` | u8     | is_dual_wield                       | |
| `+0x2C` | u8     | is_dropable                         | |
| `+0x2D` | u8     | can_buy_from_trade_npc              | |
| `+0x2E` | u8     | is_removable                        | |
| `+0x2F` | u8     | item_access_level                   | |

## Layout 41

Icon Tail holds a u32 that is `501` in most blocks, Popup Part an i32 more, and the
Message Tail a byte more after the slot list.

### Icon Tail (21 bytes)

| Offset  | Type | Field                     | Notes |
| ------- | ---- | ------------------------- | ----- |
| `+0x00` | u8   | marketable                | |
| `+0x01` | u8   | karma_type                | |
| `+0x02` | u8   | price_type                | |
| `+0x03` | u8   | trade_price_type          | |
| `+0x04` | u32  | unknown_04                | |
| `+0x08` | u8   | servant_supply_type       | |
| `+0x09` | u32  | servant_supply_value      | |
| `+0x0D` | u8   | family_inventory          | |
| `+0x0E` | u8   | season_item_type          | |
| `+0x0F` | u8   | olympic_item_type         | |
| `+0x10` | u32  | special_weapon_hit_effect | Layout 30 Tail `special_weapon_hit_effect` |
| `+0x14` | u8   | unknown_old_14            | |

### Message Tail (49 bytes)

| Offset  | Type   | Field                               | Notes |
| ------- | ------ | ----------------------------------- | ----- |
| `+0x00` | i64    | max_register_count_for_world_market | |
| `+0x08` | u8     | unknown_08                          | |
| `+0x09` | u8[34] | occupied_equip_types                | |
| `+0x2B` | u8     | is_dual_wield                       | |
| `+0x2C` | u8     | awaken_equip_type                   | |
| `+0x2D` | u8     | is_dropable                         | |
| `+0x2E` | u8     | can_buy_from_trade_npc              | |
| `+0x2F` | u8     | is_removable                        | |
| `+0x30` | u8     | item_access_level                   | |

### Popup Part (variable: 48 bytes + entries)

| Offset  | Type                                       | Field                   | Notes |
| ------- | ------------------------------------------ | ----------------------- | ----- |
| `+0x00` | u8                                         | jewel_equip_type        | |
| `+0x01` | u8                                         | jewel_color_type        | |
| `+0x02` | i32                                        | jewel_demolition_rate   | |
| `+0x06` | i32                                        | jewel_varied_level      | |
| `+0x0A` | u8                                         | collect_tool_type       | |
| `+0x0B` | i64                                        | collect_time            | |
| `+0x13` | i32                                        | drop_rate_by_kill       | |
| `+0x17` | u8                                         | is_navigation           | |
| `+0x18` | i16                                        | need_contribute         | |
| `+0x1A` | u8                                         | is_abandon              | |
| `+0x1B` | u8                                         | is_sell_from_npc        | |
| `+0x1C` | u8                                         | is_notify_world         | |
| `+0x1D` | u8                                         | avatar_type             | |
| `+0x1E` | u8                                         | target_type             | |
| `+0x1F` | u32                                        | quest_no                | |
| `+0x23` | i32                                        | destroy_probability     | |
| `+0x27` | u8                                         | is_exchange_item        | |
| `+0x28` | u64                                        | popup_result_item_count | |
| `+0x30` | Popup Result Item[popup_result_item_count] | popup_result_items      | |

### End Part (variable: 33 bytes + entries)

| Offset                   | Type                        | Field                          | Notes |
| ------------------------ | --------------------------- | ------------------------------ | ----- |
| `+0x00`                  | u32                         | cash_product_key_count         | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys              | |
| `cash_product_keys+0x00` | u8                          | is_unbreakable                 | |
| `cash_product_keys+0x01` | u8                          | barter_type                    | |
| `cash_product_keys+0x02` | u8                          | sell_at_once                   | |
| `cash_product_keys+0x03` | u8                          | random_option_type             | |
| `cash_product_keys+0x04` | u8                          | restore_type                   | |
| `cash_product_keys+0x05` | u8                          | impossible_copy                | |
| `cash_product_keys+0x06` | u32                         | equip_group_key_count          | |
| `cash_product_keys+0x0A` | u16[equip_group_key_count]  | equip_group_keys               | |
| `equip_group_keys+0x00`  | bytes[11]                   | unknown_after_equip_group_keys | |
| `equip_group_keys+0x0B`  | u8                          | unknown_equip_group_keys_0b    | |
| `equip_group_keys+0x0C`  | u32                         | key                            | |
| `equip_group_keys+0x10`  | u16                         | crystal_group                  | |
| `equip_group_keys+0x12`  | u8                          | unknown_equip_group_keys_12    | |

## Layout 40

The Message Tail has no `unknown_08`.

### Message Tail (48 bytes)

| Offset  | Type   | Field                               | Notes |
| ------- | ------ | ----------------------------------- | ----- |
| `+0x00` | i64    | max_register_count_for_world_market | |
| `+0x08` | u8[34] | occupied_equip_types                | |
| `+0x2A` | u8     | is_dual_wield                       | |
| `+0x2B` | u8     | awaken_equip_type                   | |
| `+0x2C` | u8     | is_dropable                         | |
| `+0x2D` | u8     | can_buy_from_trade_npc              | |
| `+0x2E` | u8     | is_removable                        | |
| `+0x2F` | u8     | item_access_level                   | |

## Layout 39

The Class Skill Block stores arrays with one entry per class type and servant
kind, where Layout 40 has two skill keys and two counted lists. On clients 2192 and
2196 the 1,583 pairs of item and class mesh key in the 2,594 base items I compared
are the same.

### Class Skill Block (1072 bytes)

| Offset   | Type     | Field             | Notes |
| -------- | -------- | ----------------- | ----- |
| `+0x00`  | u32[101] | skill_keys        | One skill key per class type 0 to 100 (Class Array Field Matches); `0` when none |
| `+0x194` | u16[101] | class_mesh_keys   | One item mesh key per class type, set only for class types 0 to 31: Basteer Longsword (10011) holds `1011` at index 0 (Warrior) and `7005` at index 24 (Valkyrie) on client 1784; the place of the 2016 `_itemMeshKeyList` |
| `+0x25E` | u16[31]  | servant_mesh_keys | One item mesh key per servant kind, set in 490 base blocks of client 1784. See Item Mesh Keys |
| `+0x29C` | u32[101] | second_skill_keys | The later `skill_key_2`, see Second Skill Keys |

## Layout 38

One more byte follows `is_enchantable`, and a counted list of u16 `item_improvement_keys`.

### Item Limits (95 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | i32  | required_level         | |
| `+0x04` | i32  | max_level              | |
| `+0x08` | u8   | life_exp_type          | |
| `+0x09` | i32  | life_min_level         | |
| `+0x0D` | i64  | buy_price              | |
| `+0x15` | i64  | sell_price             | |
| `+0x1D` | i64  | repair_price           | |
| `+0x25` | u16  | contents_event_type    | |
| `+0x27` | i32  | contents_event_param1  | |
| `+0x2B` | i32  | contents_event_param2  | |
| `+0x2F` | i32  | contents_event_param3  | |
| `+0x33` | u8   | commerce_type          | |
| `+0x34` | u16  | item_action_number     | |
| `+0x36` | u8   | hide_from_note         | |
| `+0x37` | u8   | is_cash                | |
| `+0x38` | u8   | is_enchantable         | |
| `+0x39` | u8   | product_category       | |
| `+0x3A` | u8   | is_term                | |
| `+0x3B` | u8   | guild_stock_level      | |
| `+0x3C` | u8   | dyeable                | |
| `+0x3D` | u8   | is_target_alive        | |
| `+0x3E` | u16  | character_id           | |
| `+0x40` | u32  | repair_endurance_count | |
| `+0x44` | u32  | mental_card_key        | |
| `+0x48` | i64  | extraction_count       | |
| `+0x50` | i64  | cron_count             | |
| `+0x58` | u8   | personal_trade         | |
| `+0x59` | u16  | max_durability         | |
| `+0x5B` | u8   | is_client_use          | |
| `+0x5C` | u8   | market_category        | |
| `+0x5D` | u8   | market_sub_category    | |
| `+0x5E` | u8   | node_free_trade        | |

### Key Part (variable: 36 bytes + lists and texts)

| Offset                         | Type                            | Field                      | Notes |
| ------------------------------ | ------------------------------- | -------------------------- | ----- |
| `+0x00`                        | u16                             | special_event_type         | |
| `+0x02`                        | u16                             | cron_key                   | |
| `+0x04`                        | u32                             | item_improvement_key_count | |
| `+0x08`                        | u32[item_improvement_key_count] | item_improvement_keys      | |
| `item_improvement_keys+0x00`   | u64                             | unknown_old_444            | |
| `item_improvement_keys+0x08`   | u16[unknown_old_444]            | unknown_old_444_entries    | |
| `unknown_old_444_entries+0x00` | u32                             | enchant_key                | |
| `unknown_old_444_entries+0x04` | str16                           | name_kr                    | |
| `name_kr+0x00`                 | str8                            | icon                       | |

## Layout 37

The Class Skill Block has no `second_skill_keys`.

### Class Skill Block (668 bytes)

| Offset   | Type     | Field             | Notes |
| -------- | -------- | ----------------- | ----- |
| `+0x00`  | u32[101] | skill_keys        | |
| `+0x194` | u16[101] | class_mesh_keys   | |
| `+0x25E` | u16[31]  | servant_mesh_keys | |

## Layout 36

One byte less follows `crystal_group`.

### End Part (variable: 32 bytes + entries)

| Offset                   | Type                        | Field                          | Notes |
| ------------------------ | --------------------------- | ------------------------------ | ----- |
| `+0x00`                  | u32                         | cash_product_key_count         | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys              | |
| `cash_product_keys+0x00` | u8                          | is_unbreakable                 | |
| `cash_product_keys+0x01` | u8                          | barter_type                    | |
| `cash_product_keys+0x02` | u8                          | sell_at_once                   | |
| `cash_product_keys+0x03` | u8                          | random_option_type             | |
| `cash_product_keys+0x04` | u8                          | restore_type                   | |
| `cash_product_keys+0x05` | u8                          | impossible_copy                | |
| `cash_product_keys+0x06` | u32                         | equip_group_key_count          | |
| `cash_product_keys+0x0A` | u16[equip_group_key_count]  | equip_group_keys               | |
| `equip_group_keys+0x00`  | bytes[11]                   | unknown_after_equip_group_keys | |
| `equip_group_keys+0x0B`  | u8                          | unknown_equip_group_keys_0b    | |
| `equip_group_keys+0x0C`  | u32                         | key                            | |
| `equip_group_keys+0x10`  | u16                         | crystal_group                  | |

## Layout 35

`max_register_count_for_world_market` is in Text Part, and the crystal group sits before the key. The
Message Tail starts with the slot list.

### Message Tail (40 bytes)

| Offset  | Type   | Field                  | Notes |
| ------- | ------ | ---------------------- | ----- |
| `+0x00` | u8[34] | occupied_equip_types   | |
| `+0x22` | u8     | is_dual_wield          | |
| `+0x23` | u8     | awaken_equip_type      | |
| `+0x24` | u8     | is_dropable            | |
| `+0x25` | u8     | can_buy_from_trade_npc | |
| `+0x26` | u8     | is_removable           | |
| `+0x27` | u8     | item_access_level      | |

### Text Part (variable: 47 bytes + texts)

| Offset                | Type  | Field                               | Notes |
| --------------------- | ----- | ----------------------------------- | ----- |
| `+0x00`               | u8    | cron_enchant_control                | |
| `+0x01`               | u32   | item_wear_skill_type                | |
| `+0x05`               | u32   | item_wear_skill_value               | |
| `+0x09`               | u32   | drop_mesh_key                       | |
| `+0x0D`               | i64   | max_register_count_for_world_market | |
| `+0x15`               | u16   | fairy_feed_key                      | |
| `+0x17`               | str16 | use_condition                       | |
| `use_condition+0x00`  | str8  | acquire_action                      | |
| `acquire_action+0x00` | str16 | description_kr                      | |

### End Part (variable: 32 bytes + entries)

| Offset                   | Type                        | Field                          | Notes |
| ------------------------ | --------------------------- | ------------------------------ | ----- |
| `+0x00`                  | u32                         | cash_product_key_count         | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys              | |
| `cash_product_keys+0x00` | u8                          | is_unbreakable                 | |
| `cash_product_keys+0x01` | u8                          | barter_type                    | |
| `cash_product_keys+0x02` | u8                          | sell_at_once                   | |
| `cash_product_keys+0x03` | u8                          | random_option_type             | |
| `cash_product_keys+0x04` | u8                          | restore_type                   | |
| `cash_product_keys+0x05` | u8                          | impossible_copy                | |
| `cash_product_keys+0x06` | u32                         | equip_group_key_count          | |
| `cash_product_keys+0x0A` | u16[equip_group_key_count]  | equip_group_keys               | |
| `equip_group_keys+0x00`  | bytes[11]                   | unknown_after_equip_group_keys | |
| `equip_group_keys+0x0B`  | u8                          | unknown_equip_group_keys_0b    | |
| `equip_group_keys+0x0C`  | u16                         | crystal_group                  | |
| `equip_group_keys+0x0E`  | u32                         | key                            | |

## Layout 34

The block has no crystal group.

### End Part (variable: 30 bytes + entries)

| Offset                   | Type                        | Field                          | Notes |
| ------------------------ | --------------------------- | ------------------------------ | ----- |
| `+0x00`                  | u32                         | cash_product_key_count         | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys              | |
| `cash_product_keys+0x00` | u8                          | is_unbreakable                 | |
| `cash_product_keys+0x01` | u8                          | barter_type                    | |
| `cash_product_keys+0x02` | u8                          | sell_at_once                   | |
| `cash_product_keys+0x03` | u8                          | random_option_type             | |
| `cash_product_keys+0x04` | u8                          | restore_type                   | |
| `cash_product_keys+0x05` | u8                          | impossible_copy                | |
| `cash_product_keys+0x06` | u32                         | equip_group_key_count          | |
| `cash_product_keys+0x0A` | u16[equip_group_key_count]  | equip_group_keys               | |
| `equip_group_keys+0x00`  | bytes[11]                   | unknown_after_equip_group_keys | |
| `equip_group_keys+0x0B`  | u8                          | unknown_equip_group_keys_0b    | |
| `equip_group_keys+0x0C`  | u32                         | key                            | |

## Layout 33

The description is the first of the four texts after the icon, and the block does
not repeat its key.

### Message Part (variable: 29 bytes + texts)

| Offset                | Type      | Field          | Notes |
| --------------------- | --------- | -------------- | ----- |
| `+0x00`               | Icon Tail | icon_tail      | |
| `+0x15`               | str16     | description_kr | |
| `description_kr+0x00` | str16[3]  | messages_kr    | |

### Text Part (variable: 39 bytes + texts)

| Offset               | Type  | Field                               | Notes |
| -------------------- | ----- | ----------------------------------- | ----- |
| `+0x00`              | u8    | cron_enchant_control                | |
| `+0x01`              | u32   | item_wear_skill_type                | |
| `+0x05`              | u32   | item_wear_skill_value               | |
| `+0x09`              | u32   | drop_mesh_key                       | |
| `+0x0D`              | i64   | max_register_count_for_world_market | |
| `+0x15`              | u16   | fairy_feed_key                      | |
| `+0x17`              | str16 | use_condition                       | |
| `use_condition+0x00` | str8  | acquire_action                      | |

### End Part (variable: 26 bytes + entries)

| Offset                   | Type                        | Field                          | Notes |
| ------------------------ | --------------------------- | ------------------------------ | ----- |
| `+0x00`                  | u32                         | cash_product_key_count         | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys              | |
| `cash_product_keys+0x00` | u8                          | is_unbreakable                 | |
| `cash_product_keys+0x01` | u8                          | barter_type                    | |
| `cash_product_keys+0x02` | u8                          | sell_at_once                   | |
| `cash_product_keys+0x03` | u8                          | random_option_type             | |
| `cash_product_keys+0x04` | u8                          | restore_type                   | |
| `cash_product_keys+0x05` | u8                          | impossible_copy                | |
| `cash_product_keys+0x06` | u32                         | equip_group_key_count          | |
| `cash_product_keys+0x0A` | u16[equip_group_key_count]  | equip_group_keys               | |
| `equip_group_keys+0x00`  | bytes[11]                   | unknown_after_equip_group_keys | |
| `equip_group_keys+0x0B`  | u8                          | unknown_equip_group_keys_0b    | |

## Layout 32

The six texts follow the lists, in the order of Layout 30, and nothing follows
`equip_group_keys`.

### Block (variable: 0 bytes + parts, size from `itemenchantoffset.dbss`)

| Offset                | Type           | Field          | Notes |
| --------------------- | -------------- | -------------- | ----- |
| `+0x00`               | Item Head      | item_head      | |
| `item_head+0x00`      | Key Part       | key_part       | |
| `key_part+0x00`       | Price Part     | price_part     | |
| `price_part+0x00`     | Popup Part     | popup_part     | |
| `popup_part+0x00`     | Character Part | character_part | |
| `character_part+0x00` | Window Part    | window_part    | |
| `window_part+0x00`    | Text Part      | text_part      | |
| `text_part+0x00`      | End Part       | end_part       | |

### Price Part (variable: 176 bytes + entries)

| Offset  | Type                                   | Field                              | Notes |
| ------- | -------------------------------------- | ---------------------------------- | ----- |
| `+0x00` | Icon Tail                              | icon_tail                          | |
| `+0x15` | Message Tail                           | message_tail                       | |
| `+0x3D` | i32[3]                                 | original_price_rates               | |
| `+0x49` | i32[3]                                 | price_rates                        | |
| `+0x55` | i64                                    | repair_time                        | |
| `+0x5D` | i64                                    | max_price                          | |
| `+0x65` | i64                                    | min_price                          | |
| `+0x6D` | i64                                    | maxest_price                       | |
| `+0x75` | i64                                    | minest_price                       | |
| `+0x7D` | i32                                    | maxest_percent_for_item_market     | |
| `+0x81` | i32                                    | minest_percent_for_item_market     | |
| `+0x85` | i64                                    | base_price_for_item_market         | |
| `+0x8D` | u16                                    | max_register_count_for_item_market | |
| `+0x8F` | i64                                    | sell_count_for_world_market        | |
| `+0x97` | i64[2]                                 | add_buy_counts_for_world_market    | |
| `+0xA7` | u8                                     | do_logging                         | |
| `+0xA8` | u64                                    | jewel_need_item_count              | |
| `+0xB0` | Jewel Need Item[jewel_need_item_count] | jewel_need_items                   | |

### Text Part (variable: 71 bytes + texts)

| Offset                     | Type  | Field                               | Notes |
| -------------------------- | ----- | ----------------------------------- | ----- |
| `+0x00`                    | u8    | cron_enchant_control                | |
| `+0x01`                    | u32   | item_wear_skill_type                | |
| `+0x05`                    | u32   | item_wear_skill_value               | |
| `+0x09`                    | u32   | drop_mesh_key                       | |
| `+0x0D`                    | i64   | max_register_count_for_world_market | |
| `+0x15`                    | u16   | fairy_feed_key                      | |
| `+0x17`                    | str16 | use_condition                       | |
| `use_condition+0x00`       | str16 | description_kr                      | |
| `description_kr+0x00`      | str16 | pattern_description                 | The first `messages_kr` text of Layout 33 |
| `pattern_description+0x00` | str8  | acquire_action                      | |
| `acquire_action+0x00`      | str16 | popup_desc_kr                       | The second `messages_kr` text of Layout 33 |
| `popup_desc_kr+0x00`       | str16 | exchange_info_kr                    | The third `messages_kr` text of Layout 33 |

### End Part (variable: 14 bytes + entries)

| Offset                   | Type                        | Field                  | Notes |
| ------------------------ | --------------------------- | ---------------------- | ----- |
| `+0x00`                  | u32                         | cash_product_key_count | |
| `+0x04`                  | u32[cash_product_key_count] | cash_product_keys      | |
| `cash_product_keys+0x00` | u8                          | is_unbreakable         | |
| `cash_product_keys+0x01` | u8                          | barter_type            | |
| `cash_product_keys+0x02` | u8                          | sell_at_once           | |
| `cash_product_keys+0x03` | u8                          | random_option_type     | |
| `cash_product_keys+0x04` | u8                          | restore_type           | |
| `cash_product_keys+0x05` | u8                          | impossible_copy        | |
| `cash_product_keys+0x06` | u32                         | equip_group_key_count  | |
| `cash_product_keys+0x0A` | u16[equip_group_key_count]  | equip_group_keys       | |

## Layout 31

The three i64 after `max_register_count_for_item_market` are not stored.

### Price Part (variable: 152 bytes + entries)

| Offset  | Type                                   | Field                              | Notes |
| ------- | -------------------------------------- | ---------------------------------- | ----- |
| `+0x00` | Icon Tail                              | icon_tail                          | |
| `+0x15` | Message Tail                           | message_tail                       | |
| `+0x3D` | i32[3]                                 | original_price_rates               | |
| `+0x49` | i32[3]                                 | price_rates                        | |
| `+0x55` | i64                                    | repair_time                        | |
| `+0x5D` | i64                                    | max_price                          | |
| `+0x65` | i64                                    | min_price                          | |
| `+0x6D` | i64                                    | maxest_price                       | |
| `+0x75` | i64                                    | minest_price                       | |
| `+0x7D` | i32                                    | maxest_percent_for_item_market     | |
| `+0x81` | i32                                    | minest_percent_for_item_market     | |
| `+0x85` | i64                                    | base_price_for_item_market         | |
| `+0x8D` | u16                                    | max_register_count_for_item_market | |
| `+0x8F` | u8                                     | do_logging                         | |
| `+0x90` | u64                                    | jewel_need_item_count              | |
| `+0x98` | Jewel Need Item[jewel_need_item_count] | jewel_need_items                   | |

## Layout 30

Up to client 1826 a block keeps the Layout 57 fields up to `enchant_fail_type` and is
laid out differently after them. The header follows the 2016 member order
(Field Names) more closely: the price fields carry six level values and four market
prices, and `is_removable`, `item_access_level` and `is_dropable` sit in it. Six
counted lists sit in the header, and eight texts follow it: the Korean name, a
condition script, the icon, the Korean description and four more. The rest is a
25-byte Tail at the end, and the block does not repeat its key.

Clients 1790 to 1826 have 34 equipment slots, and `34` for no slot. The counts in
the Notes are from client 1784, whose blocks (Layout 29) have 32 slots and are the
same otherwise. That file holds 101,374 blocks, and every one walks to its last byte.

As in Layout 57, the hex in a name after a counted list is the offset in a client
1784 block whose lists are empty. On client 1784 the lists hold entries in few
blocks: `jewel_need_items` in 244, `popup_result_items` in 12 (items 4 to 8 and
44168 to 45199), `character_entries` in 879, `item_improvement_keys` in 31,229,
`unknown_old_444` in 232, `cash_product_keys` in 7,879 and
`equip_group_keys` in 591. `contents_group_keys` holds 1 to 6 entries in every
block.

Item Head to End Part are the runs of fields between the counted lists. I split
the block there because the older layouts differ in one or two of them each.

### Block (variable: 65 bytes + lists and texts, size from `itemenchantoffset.dbss`)

| Offset                     | Type                                      | Field               | Notes |
| -------------------------- | ----------------------------------------- | ------------------- | ----- |
| `+0x00`                    | Item Head                                 | item_head           | See Item Head |
| `item_head+0x00`           | Event Part                                | event_part          | See Event Part |
| `event_part+0x00`          | Market Part                               | market_part         | See Market Part |
| `market_part+0x00`         | u8                                        | has_class_skills    | `1` in every block. See Class Skill Block |
| `market_part+0x01`         | Class Skill Block if has_class_skills = 1 | class_skills        | See Class Skill Block |
| `class_skills+0x00`        | Key Part                                  | key_part            | See Key Part |
| `key_part+0x00`            | str16                                     | name_kr             | Korean item name |
| `name_kr+0x00`             | str16                                     | use_condition       | A condition script such as `!checkcompetition()` or `getlevel()>55;`; empty in 79,995 blocks; the place of the 2016 `_useConditionString` |
| `use_condition+0x00`       | str8                                      | icon                | Icon path, as in Layout 57 |
| `icon+0x00`                | str16                                     | description_kr      | Korean item description; empty in 4,272 blocks |
| `description_kr+0x00`      | str16                                     | pattern_description | Holds the text of Layout 57's first `messages_kr` string, such as the pet script |
| `pattern_description+0x00` | str8                                      | acquire_action      | The ASCII string of Block Strings, such as `ITEM_BIC_HIT_1` |
| `acquire_action+0x00`      | str16                                     | popup_desc_kr       | Holds the text of Layout 57's second `messages_kr` string, the box prompt |
| `popup_desc_kr+0x00`       | str16                                     | exchange_info_kr    | The Exchange Info text of Layout 57's third `messages_kr` string. Set in 109 blocks |
| `exchange_info_kr+0x00`    | End Part                                  | end_part            | See End Part |

### Item Head (variable: 250 bytes + entries)

| Offset  | Type                                   | Field                 | Notes |
| ------- | -------------------------------------- | --------------------- | ----- |
| `+0x00` | Item Front                             | item_front            | See Item Front |
| `+0x67` | u64                                    | class_mask            | All 64 bits set on items for every class |
| `+0x6F` | u64                                    | servant_kinds         | |
| `+0x77` | u8                                     | sub_type              | `1` to `4` on 86 base items, `0` on the others. One value where Layout 57 has the counted `sub_types`. `Item_Table` `SubType` on every base item |
| `+0x78` | Item Limits                            | item_limits           | See Item Limits |
| `+0xF2` | u64                                    | jewel_need_item_count | Entry count, `0` to `2`. The place of the 2016 `_needItemListToPopJewel` |
| `+0xFA` | Jewel Need Item[jewel_need_item_count] | jewel_need_items      | See Jewel Need Item |

### Item Front (103 bytes)

| Offset  | Type   | Field                  | Notes |
| ------- | ------ | ---------------------- | ----- |
| `+0x00` | u32    | key                    | Repeats the packed key of the offset row |
| `+0x04` | u8     | item_type              | |
| `+0x05` | u8     | category               | |
| `+0x06` | u8     | grade                  | |
| `+0x07` | u8     | equip_type             | |
| `+0x08` | u8     | is_weapon              | |
| `+0x09` | u8     | is_sub_weapon          | |
| `+0x0A` | u8     | is_extractable         | |
| `+0x0B` | u8     | is_use_avatar_mesh     | |
| `+0x0C` | u8     | range_type             | |
| `+0x0D` | u8     | is_two_handed          | |
| `+0x0E` | u8     | equip_slot             | `34` when the item goes in no slot (`32` in Layout 29) |
| `+0x0F` | u8     | enchant_fail_type      | |
| `+0x10` | u8[34] | extended_slots         | The rest filled with `34` |
| `+0x32` | u8[34] | occupied_equip_types   | The rest filled with `92`. Up to three set entries (`11` to `59`) |
| `+0x54` | u8     | is_dual_wield          | Always 0 |
| `+0x55` | u8     | awaken_equip_type      | `0` except on 10 base items (`1` to `3`); `Item_Table` `AwakenEquipType` on every base item |
| `+0x56` | u8     | item_material          | |
| `+0x57` | i32    | weight                 | Divide by 10,000 for LT, as in Layout 57 (Class Array Field Matches) |
| `+0x5B` | u8     | stackable              | |
| `+0x5C` | u8     | do_apply_directly      | |
| `+0x5D` | u32    | expiration_minutes     | |
| `+0x61` | u8     | vested_type            | |
| `+0x62` | u8     | family_bound           | |
| `+0x63` | u8     | is_dropable            | Message Tail `+0x22` in Layout 57; the place of the 2016 `_isDropableByDead` |
| `+0x64` | u8     | for_trade              | |
| `+0x65` | u8     | trade_type             | |
| `+0x66` | u8     | can_buy_from_trade_npc | Always 0. The place of the 2016 `_canBuyFromTradeNpc` |

### Item Limits (122 bytes)

| Offset  | Type   | Field                              | Notes |
| ------- | ------ | ---------------------------------- | ----- |
| `+0x00` | i32    | required_level                     | |
| `+0x04` | i32    | max_level                          | |
| `+0x08` | u8     | life_exp_type                      | |
| `+0x09` | i32    | life_min_level                     | |
| `+0x0D` | u8     | is_removable                       | Message Tail `+0x11` in Layout 57; the place of the 2016 `_doRemoveWhenUse` |
| `+0x0E` | u8     | item_access_level                  | Message Tail `+0x5A` in Layout 57; the place of the 2016 `_itemAccessLevel` |
| `+0x0F` | i64    | buy_price                          | |
| `+0x17` | i64    | sell_price                         | |
| `+0x1F` | i32[3] | original_price_rates               | `1000000` in most blocks. The place of the 2016 `_originalPriceLevel[3]`. `Item_Table` `OriginalPriceRate_0` to `_2` |
| `+0x2B` | i32[3] | price_rates                        | The place of the 2016 `_priceLevel[3]`. `Item_Table` `PriceRate_0` to `_2` |
| `+0x37` | i64    | repair_price                       | `0` on 36,124 of the 42,559 base items; see Class Array Field Matches |
| `+0x3F` | i64    | repair_time                        | `0` on 36,082 of the 42,559 shared base items; `Item_Table` `RepairTime` with its fraction cut off |
| `+0x47` | i64    | max_price                          | `0` in 34,861 of the 51,882 base blocks with empty lists. The place of the 2016 `_maxPrice`, the next three of `_minPrice`, `_maxestPrice` and `_minestPrice` |
| `+0x4F` | i64    | min_price                          | |
| `+0x57` | i64    | maxest_price                       | |
| `+0x5F` | i64    | minest_price                       | |
| `+0x67` | i32    | maxest_percent_for_item_market     | |
| `+0x6B` | i32    | minest_percent_for_item_market     | |
| `+0x6F` | i64    | base_price_for_item_market         | A price; the place of the 2016 `_basePriceForItemMarket` |
| `+0x77` | i16    | max_register_count_for_item_market | `0`, `1`, `10`, `100` or `500` in most blocks; `Item_Table` `maxRegisterCountForItemMarket` on 98.3% of base items |
| `+0x79` | u8     | do_logging                         | `0` or `1`; `Item_Table` `doLogging` on every base item |

### Event Part (variable: 79 bytes + entries)

| Offset  | Type                            | Field                   | Notes |
| ------- | ------------------------------- | ----------------------- | ----- |
| `+0x00` | u8                              | jewel_equip_type        | `18` in every base block but five; `Item_Table` `JewelEquipType` wherever that column is set |
| `+0x01` | u8                              | jewel_color_type        | `6` in every base block but five |
| `+0x02` | i32                             | jewel_demolition_rate   | `0` in all but 232 base blocks, else `300000` to `1000000`; `Item_Table` `JewelDemolitionRate` on every base item |
| `+0x06` | i32                             | jewel_varied_level      | Always 0 |
| `+0x0A` | u16                             | contents_event_type     | `125` when using the item does nothing (Layout 57: `171`) |
| `+0x0C` | i32                             | contents_event_param1   | An i32 here, an i64 in Layout 57 |
| `+0x10` | i32                             | contents_event_param2   | An i32 here, an i64 in Layout 57 |
| `+0x14` | i32                             | contents_event_param3   | An i32 here, an i64 in Layout 57. `Item_Table` `ContentsEventParam3` on every base item |
| `+0x18` | u8                              | commerce_type           | |
| `+0x19` | u8                              | collect_tool_type       | `15` in all but 169 base blocks; the place of the 2016 `_collectToolType`; `Item_Table` `CollectToolType` wherever that column is set |
| `+0x1A` | i64                             | collect_time            | `0` in all but 169 base blocks; the place of the 2016 `_collectTime`; `Item_Table` `CollectTime` on every base item |
| `+0x22` | u16                             | item_action_number      | |
| `+0x24` | i32                             | drop_rate_by_kill       | Always 0 |
| `+0x28` | u8                              | is_navigation           | Message Tail `+0x24` in Layout 57 |
| `+0x29` | i16                             | need_contribute         | `0` in most blocks, else `2` to `50`; the place of the 2016 `_needExplorePoint`; `Item_Table` `NeedContribute` on every base item |
| `+0x2B` | u8                              | is_abandon              | `1` in 16 base blocks; `Item_Table` `IsAbandon` on every base item |
| `+0x2C` | u8                              | hide_from_note          | |
| `+0x2D` | u8                              | is_cash                 | |
| `+0x2E` | u8                              | is_enchantable          | |
| `+0x2F` | u8                              | product_category        | `1` or `2` in 13 base blocks; `Item_Table` `ProductCategory` on every base item |
| `+0x30` | u8                              | is_term                 | |
| `+0x31` | u8                              | is_sell_from_npc        | `1` in 1,531 base blocks |
| `+0x32` | u8                              | guild_stock_level       | |
| `+0x33` | u8                              | dyeable                 | |
| `+0x34` | u8                              | is_notify_world         | `1` in 496 base blocks; `Item_Table` `IsNotifyWorld` on every base item |
| `+0x35` | u8                              | avatar_type             | `1` in all but 76 base blocks |
| `+0x36` | u8                              | target_type             | `1` in 26 base blocks; `Item_Table` `TargetType` on every base item |
| `+0x37` | u8                              | is_target_alive         | |
| `+0x38` | u16                             | character_id            | |
| `+0x3A` | u32                             | quest_no                | Always 0 |
| `+0x3E` | i32                             | destroy_probability     | Always 0 |
| `+0x42` | u32                             | repair_endurance_count  | |
| `+0x46` | u8                              | is_exchange_item        | Message Tail `+0x23` in Layout 57 |
| `+0x47` | u64                             | popup_result_item_count | Entry count, `0` or `1` |
| `+0x4F` | u8[popup_result_item_count][16] | popup_result_items      | 16-byte entries. All 12 hold an i64 `1000000` and an i64 `1` |

### Market Part (variable: 86 bytes + entries)

| Offset                    | Type                                   | Field                       | Notes |
| ------------------------- | -------------------------------------- | --------------------------- | ----- |
| `+0x00`                   | u64                                    | popup_result_buff_count     | |
| `+0x08`                   | u16[popup_result_buff_count]           | popup_result_buffs          | |
| `popup_result_buffs+0x00` | u64                                    | character_entry_count       | Entry count, `0` to `19` |
| `popup_result_buffs+0x08` | Character Entry[character_entry_count] | character_entries           | See Character Entry in Layout 57 |
| `character_entries+0x00`  | u8                                     | is_remove_hide_exchange_npc | Always 0 |
| `character_entries+0x01`  | u16                                    | set_option_key              | `0` in all but 511 base blocks. A [`setoption.dbss`](setoption_dbss.md) key |
| `character_entries+0x03`  | u8                                     | is_alchemy_key_item         | |
| `character_entries+0x04`  | u16                                    | alchemy_material_no         | |
| `character_entries+0x06`  | u16                                    | alchemy_material_quality    | |
| `character_entries+0x08`  | u8                                     | is_manufacture_item         | |
| `character_entries+0x09`  | u32                                    | mental_card_key             | Equals the Layout 57 field on every shared base item but one |
| `character_entries+0x0D`  | bytes[3]                               | unknown_old_162             | Three single bytes, `0` in every base block. See Fields Named From the 2016 Struct and the Game Code |
| `character_entries+0x10`  | u8                                     | enchant_difficulty          | `0` to `4`. `Item_Table` `EnchantDifficulty` on every base item |
| `character_entries+0x11`  | i64                                    | extraction_count            | `0` in most blocks, else `13` to `60` |
| `character_entries+0x19`  | i64                                    | cron_count                  | Three times `extraction_count` in every base block |
| `character_entries+0x21`  | u8                                     | has_extraction_count        | `0` or `1`. `Item_Table` `ExtractionCount` and `CronCount`, which hold the same values |
| `character_entries+0x22`  | u8                                     | personal_trade              | |
| `character_entries+0x23`  | u8                                     | is_disposal_warehouse       | `0` or `1` |
| `character_entries+0x24`  | u8                                     | expiration_period_type      | `2` in all but 37 base blocks |
| `character_entries+0x25`  | i32                                    | expiration_period_param1    | `-1` in all but 37 base blocks. `Item_Table` `ExpirationPeriod Param1` wherever that column is set |
| `character_entries+0x29`  | i64                                    | expiration_period_param2    | `0` in all but 7 base blocks. `Item_Table` `ExpirationPeriod Param2` on every base item |
| `character_entries+0x31`  | u16                                    | max_durability              | |
| `character_entries+0x33`  | u8                                     | is_client_use               | |
| `character_entries+0x34`  | i32                                    | connect_ui                  | `-1` in most blocks, else `0` to `27`. `Item_Table` `ConnectUi` wherever that column is set |
| `character_entries+0x38`  | u8                                     | market_category             | |
| `character_entries+0x39`  | u8                                     | market_sub_category         | |
| `character_entries+0x3A`  | u8                                     | market_filter_1             | `Item_Table` `MarketFilter1` on every base item |
| `character_entries+0x3B`  | u8                                     | market_filter_2             | `0` to `4`. `Item_Table` `MarketFilter2` on every base item |
| `character_entries+0x3C`  | i32                                    | attack_type                 | `1` in every base block with empty lists |
| `character_entries+0x40`  | u32                                    | item_properties             | `0` in all but 217 base blocks. `Item_Table` `ItemProperties` on every base item |
| `character_entries+0x44`  | u8                                     | limit_damage_siege_object   | |
| `character_entries+0x45`  | u8                                     | node_free_trade             | |

### Key Part (variable: 47 bytes + entries)

| Offset                         | Type                            | Field                               | Notes |
| ------------------------------ | ------------------------------- | ----------------------------------- | ----- |
| `+0x00`                        | u16                             | special_event_type                  | `0` in all but 73 base blocks; see Class Array Field Matches |
| `+0x02`                        | u32                             | contents_group_key_count            | Entry count, `1` to `6` |
| `+0x06`                        | u32[contents_group_key_count]   | contents_group_keys                 | 32-bit values with no pattern, such as `0x6016CFF7` |
| `contents_group_keys+0x00`     | u16                             | cron_key                            | `0` to `10` |
| `contents_group_keys+0x02`     | u32                             | item_improvement_key_count          | Entry count, `0` to `3` |
| `contents_group_keys+0x06`     | u32[item_improvement_key_count] | item_improvement_keys               | |
| `item_improvement_keys+0x00`   | u64                             | unknown_old_444                     | Entry count, `0` to `14` |
| `item_improvement_keys+0x08`   | u16[unknown_old_444]            | unknown_old_444_entries             | |
| `unknown_old_444_entries+0x00` | u8                              | cron_enchant_control                | `0` or `1` |
| `unknown_old_444_entries+0x01` | u32                             | item_wear_skill_type                | `9` in most blocks |
| `unknown_old_444_entries+0x05` | u32                             | item_wear_skill_value               | `0` in most blocks |
| `unknown_old_444_entries+0x09` | u32                             | enchant_key                         | As in Layout 57: with the block's level, the key of `enchantstaticstatus.dbss`; `0` when the item has no enhancement data. Every level stores the key of its base block; see Class Array Field Matches |
| `unknown_old_444_entries+0x0D` | u32                             | drop_mesh_key                       | `0` in every block but item 720904's (`142`) |
| `unknown_old_444_entries+0x11` | i64                             | max_register_count_for_world_market | `0x7FFFFFFFFFFFFFFF` in most blocks |
| `unknown_old_444_entries+0x19` | u16                             | fairy_feed_key                      | |

### End Part (variable: 35 bytes + entries)

| Offset                   | Type                        | Field                  | Notes |
| ------------------------ | --------------------------- | ---------------------- | ----- |
| `+0x00`                  | u8                          | marketable             | Icon Tail `+0x00` in Layout 57 |
| `+0x01`                  | u32                         | cash_product_key_count | Entry count, `0` to `11` |
| `+0x05`                  | u32[cash_product_key_count] | cash_product_keys      | |
| `cash_product_keys+0x00` | Tail                        | tail                   | See Tail |
| `cash_product_keys+0x19` | u32                         | equip_group_key_count  | Entry count, `0` to `2` |
| `cash_product_keys+0x1D` | u16[equip_group_key_count]  | equip_group_keys       | |
| `equip_group_keys+0x00`  | u8                          | is_change_equip_item   | The game code of client 1784 gives this byte to Lua as `_isChangeEquipItem`. `0` in every base block |

### Tail (25 bytes)

| Offset  | Type     | Field                     | Notes |
| ------- | -------- | ------------------------- | ----- |
| `+0x00` | u8       | is_unbreakable            | `0` or `1` |
| `+0x01` | u8       | karma_type                | Icon Tail `+0x01` in Layout 57 |
| `+0x02` | u8       | price_type                | `7` in all but four blocks |
| `+0x03` | u8       | trade_price_type          | `0` or `6` |
| `+0x04` | bytes[4] | unknown_04                | Always 0 |
| `+0x08` | u8       | servant_supply_type       | `2` in all but 251 blocks; `Item_Table` `ServantSupplyType` wherever that column is set |
| `+0x09` | u32      | servant_supply_value      | `0` on 42,352 of the 42,559 shared base items; `Item_Table` `ServantSupplyValue` wherever that column is set |
| `+0x0D` | u8       | barter_type               | Message Tail `+0x1B` in Layout 57 |
| `+0x0E` | u8       | sell_at_once              | `0` or `1`; `Item_Table` `SellAtOnce` on every base item |
| `+0x0F` | u8       | random_option_type        | `3` in every block |
| `+0x10` | u8       | family_inventory          | Icon Tail `+0x0D` in Layout 57 |
| `+0x11` | u8       | restore_type              | `0` or `1`; `Item_Table` `RestoreType` on every base item |
| `+0x12` | u8       | season_item_type          | `Item_Table` `SeasonItemType` on every base item; the client 3473 value on 40,645 of the 45,896 shared base items |
| `+0x13` | u8       | impossible_copy           | `0` or `1`; `Item_Table` `ImpossibleCopy` on every base item |
| `+0x14` | u8       | olympic_item_type         | `0` to `2`; `Item_Table` `OlympicItemType` on every base item |
| `+0x15` | u32      | special_weapon_hit_effect | `501` in all but 171 blocks; `Item_Table` `SpecialWeaponHitEffect` wherever that column is set |

## Layout 29

Clients 1754 to 1784 have 32 equipment slots, and `32` for no slot.

### Item Head (variable: 246 bytes + entries)

| Offset  | Type                                   | Field                 | Notes |
| ------- | -------------------------------------- | --------------------- | ----- |
| `+0x00` | Item Front                             | item_front            | |
| `+0x63` | u64                                    | class_mask            | |
| `+0x6B` | u64                                    | servant_kinds         | |
| `+0x73` | u8                                     | sub_type              | |
| `+0x74` | Item Limits                            | item_limits           | |
| `+0xEE` | u64                                    | jewel_need_item_count | |
| `+0xF6` | Jewel Need Item[jewel_need_item_count] | jewel_need_items      | |

### Item Front (99 bytes)

| Offset  | Type   | Field                  | Notes |
| ------- | ------ | ---------------------- | ----- |
| `+0x00` | u32    | key                    | |
| `+0x04` | u8     | item_type              | |
| `+0x05` | u8     | category               | |
| `+0x06` | u8     | grade                  | |
| `+0x07` | u8     | equip_type             | |
| `+0x08` | u8     | is_weapon              | |
| `+0x09` | u8     | is_sub_weapon          | |
| `+0x0A` | u8     | is_extractable         | |
| `+0x0B` | u8     | is_use_avatar_mesh     | |
| `+0x0C` | u8     | range_type             | |
| `+0x0D` | u8     | is_two_handed          | |
| `+0x0E` | u8     | equip_slot             | |
| `+0x0F` | u8     | enchant_fail_type      | |
| `+0x10` | u8[32] | extended_slots         | |
| `+0x30` | u8[32] | occupied_equip_types   | |
| `+0x50` | u8     | is_dual_wield          | |
| `+0x51` | u8     | awaken_equip_type      | |
| `+0x52` | u8     | item_material          | |
| `+0x53` | i32    | weight                 | |
| `+0x57` | u8     | stackable              | |
| `+0x58` | u8     | do_apply_directly      | |
| `+0x59` | u32    | expiration_minutes     | |
| `+0x5D` | u8     | vested_type            | |
| `+0x5E` | u8     | family_bound           | |
| `+0x5F` | u8     | is_dropable            | |
| `+0x60` | u8     | for_trade              | |
| `+0x61` | u8     | trade_type             | |
| `+0x62` | u8     | can_buy_from_trade_npc | |

## Layout 28

The byte `is_change_equip_item` is not there.

### End Part (variable: 34 bytes + entries)

| Offset                   | Type                        | Field                  | Notes |
| ------------------------ | --------------------------- | ---------------------- | ----- |
| `+0x00`                  | u8                          | marketable             | |
| `+0x01`                  | u32                         | cash_product_key_count | |
| `+0x05`                  | u32[cash_product_key_count] | cash_product_keys      | |
| `cash_product_keys+0x00` | Tail                        | tail                   | |
| `cash_product_keys+0x19` | u32                         | equip_group_key_count  | |
| `cash_product_keys+0x1D` | u16[equip_group_key_count]  | equip_group_keys       | |

## Layout 27

The counted list after the Tail is not there.

### End Part (variable: 30 bytes + entries)

| Offset                   | Type                        | Field                  | Notes |
| ------------------------ | --------------------------- | ---------------------- | ----- |
| `+0x00`                  | u8                          | marketable             | |
| `+0x01`                  | u32                         | cash_product_key_count | |
| `+0x05`                  | u32[cash_product_key_count] | cash_product_keys      | |
| `cash_product_keys+0x00` | Tail                        | tail                   | |

## Layout 26

The third contents event value is not there. Client 1481 has the block of Layout 25
with one servant kind less, which adds up to the same size, so both fit here. On
that client `special_event_type` is the last entry of `servant_mesh_keys`.

### Event Part (variable: 75 bytes + entries)

| Offset  | Type                            | Field                   | Notes |
| ------- | ------------------------------- | ----------------------- | ----- |
| `+0x00` | u8                              | jewel_equip_type        | |
| `+0x01` | u8                              | jewel_color_type        | |
| `+0x02` | i32                             | jewel_demolition_rate   | |
| `+0x06` | i32                             | jewel_varied_level      | |
| `+0x0A` | u16                             | contents_event_type     | |
| `+0x0C` | i32                             | contents_event_param1   | |
| `+0x10` | i32                             | contents_event_param2   | |
| `+0x14` | u8                              | commerce_type           | |
| `+0x15` | u8                              | collect_tool_type       | |
| `+0x16` | i64                             | collect_time            | |
| `+0x1E` | u16                             | item_action_number      | |
| `+0x20` | i32                             | drop_rate_by_kill       | |
| `+0x24` | u8                              | is_navigation           | |
| `+0x25` | i16                             | need_contribute         | |
| `+0x27` | u8                              | is_abandon              | |
| `+0x28` | u8                              | hide_from_note          | |
| `+0x29` | u8                              | is_cash                 | |
| `+0x2A` | u8                              | is_enchantable          | |
| `+0x2B` | u8                              | product_category        | |
| `+0x2C` | u8                              | is_term                 | |
| `+0x2D` | u8                              | is_sell_from_npc        | |
| `+0x2E` | u8                              | guild_stock_level       | |
| `+0x2F` | u8                              | dyeable                 | |
| `+0x30` | u8                              | is_notify_world         | |
| `+0x31` | u8                              | avatar_type             | |
| `+0x32` | u8                              | target_type             | |
| `+0x33` | u8                              | is_target_alive         | |
| `+0x34` | u16                             | character_id            | |
| `+0x36` | u32                             | quest_no                | |
| `+0x3A` | i32                             | destroy_probability     | |
| `+0x3E` | u32                             | repair_endurance_count  | |
| `+0x42` | u8                              | is_exchange_item        | |
| `+0x43` | u64                             | popup_result_item_count | |
| `+0x4B` | u8[popup_result_item_count][16] | popup_result_items      | |

## Layout 25

Two bytes that are always 0 follow `special_event_type`.

### Key Part (variable: 49 bytes + entries)

| Offset                         | Type                            | Field                               | Notes |
| ------------------------------ | ------------------------------- | ----------------------------------- | ----- |
| `+0x00`                        | u16                             | special_event_type                  | |
| `+0x02`                        | bytes[2]                        | unknown_after_special_event_type    | |
| `+0x04`                        | u32                             | contents_group_key_count            | |
| `+0x08`                        | u32[contents_group_key_count]   | contents_group_keys                 | |
| `contents_group_keys+0x00`     | u16                             | cron_key                            | |
| `contents_group_keys+0x02`     | u32                             | item_improvement_key_count          | |
| `contents_group_keys+0x06`     | u32[item_improvement_key_count] | item_improvement_keys               | |
| `item_improvement_keys+0x00`   | u64                             | unknown_old_444                     | |
| `item_improvement_keys+0x08`   | u16[unknown_old_444]            | unknown_old_444_entries             | |
| `unknown_old_444_entries+0x00` | u8                              | cron_enchant_control                | |
| `unknown_old_444_entries+0x01` | u32                             | item_wear_skill_type                | `9` in most blocks |
| `unknown_old_444_entries+0x05` | u32                             | item_wear_skill_value               | `0` in most blocks |
| `unknown_old_444_entries+0x09` | u32                             | enchant_key                         | |
| `unknown_old_444_entries+0x0D` | u32                             | drop_mesh_key                       | |
| `unknown_old_444_entries+0x11` | i64                             | max_register_count_for_world_market | |
| `unknown_old_444_entries+0x19` | u16                             | fairy_feed_key                      | |

## Layout 24

`servant_mesh_keys` has 30 servant kinds, and Tail `unknown_15`
is one byte in place of `special_weapon_hit_effect`.

### Class Skill Block (666 bytes)

| Offset   | Type     | Field             | Notes |
| -------- | -------- | ----------------- | ----- |
| `+0x00`  | u32[101] | skill_keys        | |
| `+0x194` | u16[101] | class_mesh_keys   | |
| `+0x25E` | u16[30]  | servant_mesh_keys | |

### Tail (22 bytes)

| Offset  | Type     | Field                | Notes |
| ------- | -------- | -------------------- | ----- |
| `+0x00` | u8       | is_unbreakable       | |
| `+0x01` | u8       | karma_type           | |
| `+0x02` | u8       | price_type           | |
| `+0x03` | u8       | trade_price_type     | |
| `+0x04` | bytes[4] | unknown_04           | |
| `+0x08` | u8       | servant_supply_type  | |
| `+0x09` | u32      | servant_supply_value | |
| `+0x0D` | u8       | barter_type          | |
| `+0x0E` | u8       | sell_at_once         | |
| `+0x0F` | u8       | random_option_type   | |
| `+0x10` | u8       | family_inventory     | |
| `+0x11` | u8       | restore_type         | |
| `+0x12` | u8       | season_item_type     | |
| `+0x13` | u8       | impossible_copy      | |
| `+0x14` | u8       | olympic_item_type    | |
| `+0x15` | u8       | is_sell_from_npc     | |

## Layout 23

Tail `unknown_15` is not there.

### Tail (21 bytes)

| Offset  | Type     | Field                | Notes |
| ------- | -------- | -------------------- | ----- |
| `+0x00` | u8       | is_unbreakable       | |
| `+0x01` | u8       | karma_type           | |
| `+0x02` | u8       | price_type           | |
| `+0x03` | u8       | trade_price_type     | |
| `+0x04` | bytes[4] | unknown_04           | |
| `+0x08` | u8       | servant_supply_type  | |
| `+0x09` | u32      | servant_supply_value | |
| `+0x0D` | u8       | barter_type          | |
| `+0x0E` | u8       | sell_at_once         | |
| `+0x0F` | u8       | random_option_type   | |
| `+0x10` | u8       | family_inventory     | |
| `+0x11` | u8       | restore_type         | |
| `+0x12` | u8       | season_item_type     | |
| `+0x13` | u8       | impossible_copy      | |
| `+0x14` | u8       | olympic_item_type    | |

## Layout 22

One u32 sits in the place of the counted `item_improvement_keys`.

### Key Part (variable: 49 bytes + entries)

| Offset                         | Type                          | Field                               | Notes |
| ------------------------------ | ----------------------------- | ----------------------------------- | ----- |
| `+0x00`                        | u16                           | special_event_type                  | |
| `+0x02`                        | bytes[2]                      | unknown_after_special_event_type    | |
| `+0x04`                        | u32                           | contents_group_key_count            | |
| `+0x08`                        | u32[contents_group_key_count] | contents_group_keys                 | |
| `contents_group_keys+0x00`     | u16                           | cron_key                            | |
| `contents_group_keys+0x02`     | u32                           | unknown_old_440_entry               | `0` when none |
| `contents_group_keys+0x06`     | u64                           | unknown_old_444                     | |
| `contents_group_keys+0x0E`     | u16[unknown_old_444]          | unknown_old_444_entries             | |
| `unknown_old_444_entries+0x00` | u8                            | cron_enchant_control                | |
| `unknown_old_444_entries+0x01` | u32                           | item_wear_skill_type                | `9` in most blocks |
| `unknown_old_444_entries+0x05` | u32                           | item_wear_skill_value               | `0` in most blocks |
| `unknown_old_444_entries+0x09` | u32                           | enchant_key                         | |
| `unknown_old_444_entries+0x0D` | u32                           | drop_mesh_key                       | |
| `unknown_old_444_entries+0x11` | i64                           | max_register_count_for_world_market | |
| `unknown_old_444_entries+0x19` | u16                           | fairy_feed_key                      | |

## Layout 21

`servant_mesh_keys` has 29 servant kinds, and Tail `olympic_item_type` is not there.

### Class Skill Block (664 bytes)

| Offset   | Type     | Field             | Notes |
| -------- | -------- | ----------------- | ----- |
| `+0x00`  | u32[101] | skill_keys        | |
| `+0x194` | u16[101] | class_mesh_keys   | |
| `+0x25E` | u16[29]  | servant_mesh_keys | |

### Tail (20 bytes)

| Offset  | Type     | Field                | Notes |
| ------- | -------- | -------------------- | ----- |
| `+0x00` | u8       | is_unbreakable       | |
| `+0x01` | u8       | karma_type           | |
| `+0x02` | u8       | price_type           | |
| `+0x03` | u8       | trade_price_type     | |
| `+0x04` | bytes[4] | unknown_04           | |
| `+0x08` | u8       | servant_supply_type  | |
| `+0x09` | u32      | servant_supply_value | |
| `+0x0D` | u8       | barter_type          | |
| `+0x0E` | u8       | sell_at_once         | |
| `+0x0F` | u8       | random_option_type   | |
| `+0x10` | u8       | family_inventory     | |
| `+0x11` | u8       | restore_type         | |
| `+0x12` | u8       | season_item_type     | |
| `+0x13` | u8       | impossible_copy      | |

## Layout 20

Tail `sell_at_once` and `impossible_copy` are not there.

### Tail (18 bytes)

| Offset  | Type     | Field                | Notes |
| ------- | -------- | -------------------- | ----- |
| `+0x00` | u8       | is_unbreakable       | |
| `+0x01` | u8       | karma_type           | |
| `+0x02` | u8       | price_type           | |
| `+0x03` | u8       | trade_price_type     | |
| `+0x04` | bytes[4] | unknown_04           | |
| `+0x08` | u8       | servant_supply_type  | |
| `+0x09` | u32      | servant_supply_value | |
| `+0x0D` | u8       | barter_type          | |
| `+0x0E` | u8       | random_option_type   | |
| `+0x0F` | u8       | family_inventory     | |
| `+0x10` | u8       | restore_type         | |
| `+0x11` | u8       | season_item_type     | |

## Layout 19

The entries of the counted list before the Tail are u16.

### End Part (variable: 23 bytes + entries)

| Offset                   | Type                        | Field                  | Notes |
| ------------------------ | --------------------------- | ---------------------- | ----- |
| `+0x00`                  | u8                          | marketable             | |
| `+0x01`                  | u32                         | cash_product_key_count | |
| `+0x05`                  | u16[cash_product_key_count] | cash_product_keys      | |
| `cash_product_keys+0x00` | Tail                        | tail                   | |

## Layout 18

Tail `season_item_type` is not there.

### Tail (17 bytes)

| Offset  | Type     | Field                | Notes |
| ------- | -------- | -------------------- | ----- |
| `+0x00` | u8       | is_unbreakable       | |
| `+0x01` | u8       | karma_type           | |
| `+0x02` | u8       | price_type           | |
| `+0x03` | u8       | trade_price_type     | |
| `+0x04` | bytes[4] | unknown_04           | |
| `+0x08` | u8       | servant_supply_type  | |
| `+0x09` | u32      | servant_supply_value | |
| `+0x0D` | u8       | barter_type          | |
| `+0x0E` | u8       | random_option_type   | |
| `+0x0F` | u8       | family_inventory     | |
| `+0x10` | u8       | restore_type         | |

## Layout 17

The Tail ends at `enchant_fail_type`, so there is no `family_inventory`.

### Tail (15 bytes)

| Offset  | Type     | Field                | Notes |
| ------- | -------- | -------------------- | ----- |
| `+0x00` | u8       | is_unbreakable       | |
| `+0x01` | u8       | karma_type           | |
| `+0x02` | u8       | price_type           | |
| `+0x03` | u8       | trade_price_type     | |
| `+0x04` | bytes[4] | unknown_04           | |
| `+0x08` | u8       | servant_supply_type  | |
| `+0x09` | u32      | servant_supply_value | |
| `+0x0D` | u8       | barter_type          | |
| `+0x0E` | u8       | random_option_type   | |

## Layout 16

`sub_type` is not there.

### Item Head (variable: 245 bytes + entries)

| Offset  | Type                                   | Field                 | Notes |
| ------- | -------------------------------------- | --------------------- | ----- |
| `+0x00` | Item Front                             | item_front            | |
| `+0x63` | u64                                    | class_mask            | |
| `+0x6B` | u64                                    | servant_kinds         | |
| `+0x73` | Item Limits                            | item_limits           | |
| `+0xED` | u64                                    | jewel_need_item_count | |
| `+0xF5` | Jewel Need Item[jewel_need_item_count] | jewel_need_items      | |

## Layout 15

Tail `enchant_fail_type` is not there.

### Tail (14 bytes)

| Offset  | Type     | Field                | Notes |
| ------- | -------- | -------------------- | ----- |
| `+0x00` | u8       | is_unbreakable       | |
| `+0x01` | u8       | karma_type           | |
| `+0x02` | u8       | price_type           | |
| `+0x03` | u8       | trade_price_type     | |
| `+0x04` | bytes[4] | unknown_04           | |
| `+0x08` | u8       | servant_supply_type  | |
| `+0x09` | u32      | servant_supply_value | |
| `+0x0D` | u8       | barter_type          | |

## Layout 14

`class_mask` and `servant_kinds` are one byte per class type and per servant kind
(Class and Servant Flags).

### Item Head (variable: 290 bytes + entries)

| Offset   | Type                                   | Field                 | Notes |
| -------- | -------------------------------------- | --------------------- | ----- |
| `+0x00`  | Item Front                             | item_front            | |
| `+0x63`  | u8[32]                                 | class_flags           | `1` when the class type of that index can use the item. See Class and Servant Flags |
| `+0x83`  | u8[29]                                 | servant_flags         | `1` when the servant kind of that index can use the item |
| `+0xA0`  | Item Limits                            | item_limits           | |
| `+0x11A` | u64                                    | jewel_need_item_count | |
| `+0x122` | Jewel Need Item[jewel_need_item_count] | jewel_need_items      | |

## Layout 13

The Tail ends with one more u32.

### Tail (18 bytes)

| Offset  | Type     | Field                     | Notes |
| ------- | -------- | ------------------------- | ----- |
| `+0x00` | u8       | is_unbreakable            | |
| `+0x01` | u8       | karma_type                | |
| `+0x02` | u8       | price_type                | |
| `+0x03` | u8       | trade_price_type          | |
| `+0x04` | bytes[4] | unknown_04                | |
| `+0x08` | u8       | servant_supply_type       | |
| `+0x09` | u32      | servant_supply_value      | |
| `+0x0D` | u8       | barter_type               | |
| `+0x0E` | u32      | unknown_after_barter_type | |

## Layout 12

The Class Skill Block stores a value per servant kind and a second skill key per
class type (Second Skill Keys), and `is_enchantable` is not there.

### Event Part (variable: 74 bytes + entries)

| Offset  | Type                            | Field                   | Notes |
| ------- | ------------------------------- | ----------------------- | ----- |
| `+0x00` | u8                              | jewel_equip_type        | |
| `+0x01` | u8                              | jewel_color_type        | |
| `+0x02` | i32                             | jewel_demolition_rate   | |
| `+0x06` | i32                             | jewel_varied_level      | |
| `+0x0A` | u16                             | contents_event_type     | |
| `+0x0C` | i32                             | contents_event_param1   | |
| `+0x10` | i32                             | contents_event_param2   | |
| `+0x14` | u8                              | commerce_type           | |
| `+0x15` | u8                              | collect_tool_type       | |
| `+0x16` | i64                             | collect_time            | |
| `+0x1E` | u16                             | item_action_number      | |
| `+0x20` | i32                             | drop_rate_by_kill       | |
| `+0x24` | u8                              | is_navigation           | |
| `+0x25` | i16                             | need_contribute         | |
| `+0x27` | u8                              | is_abandon              | |
| `+0x28` | u8                              | hide_from_note          | |
| `+0x29` | u8                              | is_cash                 | |
| `+0x2A` | u8                              | product_category        | |
| `+0x2B` | u8                              | is_term                 | |
| `+0x2C` | u8                              | is_sell_from_npc        | |
| `+0x2D` | u8                              | guild_stock_level       | |
| `+0x2E` | u8                              | dyeable                 | |
| `+0x2F` | u8                              | is_notify_world         | |
| `+0x30` | u8                              | avatar_type             | |
| `+0x31` | u8                              | target_type             | |
| `+0x32` | u8                              | is_target_alive         | |
| `+0x33` | u16                             | character_id            | |
| `+0x35` | u32                             | quest_no                | |
| `+0x39` | i32                             | destroy_probability     | |
| `+0x3D` | u32                             | repair_endurance_count  | |
| `+0x41` | u8                              | is_exchange_item        | |
| `+0x42` | u64                             | popup_result_item_count | |
| `+0x4A` | u8[popup_result_item_count][16] | popup_result_items      | |

### Class Skill Block (1184 bytes)

| Offset   | Type     | Field                  | Notes |
| -------- | -------- | ---------------------- | ----- |
| `+0x00`  | u32[101] | skill_keys             | |
| `+0x194` | u16[101] | class_mesh_keys        | |
| `+0x25E` | u16[29]  | servant_mesh_keys      | |
| `+0x298` | u32[29]  | unknown_servant_values | `0` in every base block of clients 1192 to 1246 |
| `+0x30C` | u32[101] | second_skill_keys      | `skill_key_2` of the newer layouts, one per class type. See Second Skill Keys |

## Layout 11

The u32 at the end of the Tail is not there.

### Tail (14 bytes)

| Offset  | Type     | Field                | Notes |
| ------- | -------- | -------------------- | ----- |
| `+0x00` | u8       | is_unbreakable       | |
| `+0x01` | u8       | karma_type           | |
| `+0x02` | u8       | price_type           | |
| `+0x03` | u8       | trade_price_type     | |
| `+0x04` | bytes[4] | unknown_04           | |
| `+0x08` | u8       | servant_supply_type  | |
| `+0x09` | u32      | servant_supply_value | |
| `+0x0D` | u8       | barter_type          | |

## Layout 10

There are 27 servant kinds.

### Item Head (variable: 288 bytes + entries)

| Offset   | Type                                   | Field                 | Notes |
| -------- | -------------------------------------- | --------------------- | ----- |
| `+0x00`  | Item Front                             | item_front            | |
| `+0x63`  | u8[32]                                 | class_flags           | `1` when the class type of that index can use the item. See Class and Servant Flags |
| `+0x83`  | u8[27]                                 | servant_flags         | `1` when the servant kind of that index can use the item |
| `+0x9E`  | Item Limits                            | item_limits           | |
| `+0x118` | u64                                    | jewel_need_item_count | |
| `+0x120` | Jewel Need Item[jewel_need_item_count] | jewel_need_items      | |

### Class Skill Block (1172 bytes)

| Offset   | Type     | Field                  | Notes |
| -------- | -------- | ---------------------- | ----- |
| `+0x00`  | u32[101] | skill_keys             | |
| `+0x194` | u16[101] | class_mesh_keys        | |
| `+0x25E` | u16[27]  | servant_mesh_keys      | |
| `+0x294` | u32[27]  | unknown_servant_values | `0` in every base block of clients 1192 to 1246 |
| `+0x300` | u32[101] | second_skill_keys      | `skill_key_2` of the newer layouts, one per class type. See Second Skill Keys |

## Layout 9

The Tail ends at `trade_price_type`.

### Tail (4 bytes)

| Offset  | Type | Field            | Notes |
| ------- | ---- | ---------------- | ----- |
| `+0x00` | u8   | is_unbreakable   | |
| `+0x01` | u8   | karma_type       | |
| `+0x02` | u8   | price_type       | |
| `+0x03` | u8   | trade_price_type | |

## Layout 8

The Tail ends at `karma_type`.

### Tail (2 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u8   | is_unbreakable | |
| `+0x01` | u8   | karma_type     | |

## Layout 7

The file starts with `PABR`, and the blocks point into a string table at its end
instead of storing their texts. The offset file stores a u64 offset and no size: a
block ends where its fields do.

### File Layout

`itemenchant.dbss` of clients 1183 and 1187, and its `#na#itemenchant.dbss` copy
on clients 1096 to 1109:

| Offset              | Type         | Field        | Notes |
| ------------------- | ------------ | ------------ | ----- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR` |
| `+0x04`             | u32          | count        | Block count |
| `+0x08`             | Block[count] | blocks       | Contiguous, in the order of `data_offset` |
| `blocks+0x00`       | String Table | string_table | See String Table |
| `string_table+0x00` | u32          | table_start  | Byte offset of `string_table` |
| `string_table+0x04` | u32          | zero         | Always `0` |

### Block (variable: 33 bytes + lists)

| Offset              | Type                                      | Field                   | Notes |
| ------------------- | ----------------------------------------- | ----------------------- | ----- |
| `+0x00`             | Item Head                                 | item_head               | |
| `item_head+0x00`    | Event Part                                | event_part              | |
| `event_part+0x00`   | Market Part                               | market_part             | |
| `market_part+0x00`  | u8                                        | has_class_skills        | |
| `market_part+0x01`  | Class Skill Block if has_class_skills = 1 | class_skills            | |
| `class_skills+0x00` | Key Part                                  | key_part                | |
| `key_part+0x00`     | u32                                       | name_kr_ref             | Index into `strings` |
| `key_part+0x04`     | u32                                       | use_condition_ref       | |
| `key_part+0x08`     | u32                                       | icon_ref                | |
| `key_part+0x0C`     | u32                                       | description_kr_ref      | |
| `key_part+0x10`     | u32                                       | pattern_description_ref | |
| `key_part+0x14`     | u32                                       | acquire_action_ref      | |
| `key_part+0x18`     | u32                                       | popup_desc_kr_ref       | |
| `key_part+0x1C`     | u32                                       | exchange_info_kr_ref    | |
| `key_part+0x20`     | End Part                                  | end_part                | |

### `itemenchantoffset.dbss`

| Offset              | Type              | Field        | Notes |
| ------------------- | ----------------- | ------------ | ----- |
| `+0x00`             | char[4]           | magic        | ASCII `PABR` |
| `+0x04`             | u32               | count        | Block count |
| `+0x08`             | Offset Row[count] | rows         | See Offset Row |
| `rows+0x00`         | String Table      | string_table | Empty |
| `string_table+0x00` | u32               | table_start  | Byte offset of `string_table` |
| `string_table+0x04` | u32               | zero         | Always `0` |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes |
| ------- | ---- | ----------- | ----- |
| `+0x00` | u32  | key         | |
| `+0x04` | u64  | data_offset | |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | |
| `+0x04` | pstr[string_count] | strings      | The texts of the blocks, one entry per text |

## Layout 6

`awaken_equip_type` is not there.

### Item Head (variable: 287 bytes + entries)

| Offset   | Type                                   | Field                 | Notes |
| -------- | -------------------------------------- | --------------------- | ----- |
| `+0x00`  | Item Front                             | item_front            | |
| `+0x62`  | u8[32]                                 | class_flags           | `1` when the class type of that index can use the item. See Class and Servant Flags |
| `+0x82`  | u8[27]                                 | servant_flags         | `1` when the servant kind of that index can use the item |
| `+0x9D`  | Item Limits                            | item_limits           | |
| `+0x117` | u64                                    | jewel_need_item_count | |
| `+0x11F` | Jewel Need Item[jewel_need_item_count] | jewel_need_items      | |

### Item Front (98 bytes)

| Offset  | Type   | Field                  | Notes |
| ------- | ------ | ---------------------- | ----- |
| `+0x00` | u32    | key                    | |
| `+0x04` | u8     | item_type              | |
| `+0x05` | u8     | category               | |
| `+0x06` | u8     | grade                  | |
| `+0x07` | u8     | equip_type             | |
| `+0x08` | u8     | is_weapon              | |
| `+0x09` | u8     | is_sub_weapon          | |
| `+0x0A` | u8     | is_extractable         | |
| `+0x0B` | u8     | is_use_avatar_mesh     | |
| `+0x0C` | u8     | range_type             | |
| `+0x0D` | u8     | is_two_handed          | |
| `+0x0E` | u8     | equip_slot             | |
| `+0x0F` | u8     | enchant_fail_type      | |
| `+0x10` | u8[32] | extended_slots         | |
| `+0x30` | u8[32] | occupied_equip_types   | |
| `+0x50` | u8     | is_dual_wield          | |
| `+0x51` | u8     | item_material          | |
| `+0x52` | i32    | weight                 | |
| `+0x56` | u8     | stackable              | |
| `+0x57` | u8     | do_apply_directly      | |
| `+0x58` | u32    | expiration_minutes     | |
| `+0x5C` | u8     | vested_type            | |
| `+0x5D` | u8     | family_bound           | |
| `+0x5E` | u8     | is_dropable            | |
| `+0x5F` | u8     | for_trade              | |
| `+0x60` | u8     | trade_type             | |
| `+0x61` | u8     | can_buy_from_trade_npc | |

## Layout 5

The Tail is one byte.

### Tail (1 byte)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u8   | is_unbreakable | |

## Layout 4

The class arrays have 32 class types.

### Class Skill Block (482 bytes)

| Offset   | Type    | Field                  | Notes |
| -------- | ------- | ---------------------- | ----- |
| `+0x00`  | u32[32] | skill_keys             | |
| `+0x80`  | u16[32] | class_mesh_keys        | |
| `+0xC0`  | u16[27] | servant_mesh_keys      | |
| `+0xF6`  | u32[27] | unknown_servant_values | `0` in every base block of clients 1192 to 1246 |
| `+0x162` | u32[32] | second_skill_keys      | `skill_key_2` of the newer layouts, one per class type. See Second Skill Keys |

## Layout 3

There are 24 servant kinds and no second skill keys.

### Item Head (variable: 284 bytes + entries)

| Offset   | Type                                   | Field                 | Notes |
| -------- | -------------------------------------- | --------------------- | ----- |
| `+0x00`  | Item Front                             | item_front            | |
| `+0x62`  | u8[32]                                 | class_flags           | `1` when the class type of that index can use the item. See Class and Servant Flags |
| `+0x82`  | u8[24]                                 | servant_flags         | `1` when the servant kind of that index can use the item |
| `+0x9A`  | Item Limits                            | item_limits           | |
| `+0x114` | u64                                    | jewel_need_item_count | |
| `+0x11C` | Jewel Need Item[jewel_need_item_count] | jewel_need_items      | |

### Class Skill Block (336 bytes)

| Offset  | Type    | Field                  | Notes |
| ------- | ------- | ---------------------- | ----- |
| `+0x00` | u32[32] | skill_keys             | |
| `+0x80` | u16[32] | class_mesh_keys        | |
| `+0xC0` | u16[24] | servant_mesh_keys      | |
| `+0xF0` | u32[24] | unknown_servant_values | `0` in every base block of clients 1192 to 1246 |

## Layout 2

There are 23 servant kinds.

### Item Head (variable: 283 bytes + entries)

| Offset   | Type                                   | Field                 | Notes |
| -------- | -------------------------------------- | --------------------- | ----- |
| `+0x00`  | Item Front                             | item_front            | |
| `+0x62`  | u8[32]                                 | class_flags           | `1` when the class type of that index can use the item. See Class and Servant Flags |
| `+0x82`  | u8[23]                                 | servant_flags         | `1` when the servant kind of that index can use the item |
| `+0x99`  | Item Limits                            | item_limits           | |
| `+0x113` | u64                                    | jewel_need_item_count | |
| `+0x11B` | Jewel Need Item[jewel_need_item_count] | jewel_need_items      | |

### Class Skill Block (330 bytes)

| Offset  | Type    | Field                  | Notes |
| ------- | ------- | ---------------------- | ----- |
| `+0x00` | u32[32] | skill_keys             | |
| `+0x80` | u16[32] | class_mesh_keys        | |
| `+0xC0` | u16[23] | servant_mesh_keys      | |
| `+0xEE` | u32[23] | unknown_servant_values | `0` in every base block of clients 1192 to 1246 |

## Layout 1

The block of an item with an enhancement record holds a copy of that record
(Enchant Part), and there is no Tail.

### Block (variable: 34 bytes + lists)

| Offset              | Type                                      | Field                   | Notes |
| ------------------- | ----------------------------------------- | ----------------------- | ----- |
| `+0x00`             | Item Head                                 | item_head               | |
| `item_head+0x00`    | Event Part                                | event_part              | |
| `event_part+0x00`   | Market Part                               | market_part             | |
| `market_part+0x00`  | u8                                        | has_enchant_part        | `1` on 46,406 of the 67,549 blocks of client 1096, all 37,245 above level `0` among them |
| `market_part+0x01`  | Enchant Part if has_enchant_part = 1      | enchant_part            | |
| `enchant_part+0x00` | u8                                        | has_class_skills        | |
| `enchant_part+0x01` | Class Skill Block if has_class_skills = 1 | class_skills            | |
| `class_skills+0x00` | Key Part                                  | key_part                | |
| `key_part+0x00`     | u32                                       | name_kr_ref             | Index into `strings` |
| `key_part+0x04`     | u32                                       | use_condition_ref       | |
| `key_part+0x08`     | u32                                       | icon_ref                | |
| `key_part+0x0C`     | u32                                       | description_kr_ref      | |
| `key_part+0x10`     | u32                                       | pattern_description_ref | |
| `key_part+0x14`     | u32                                       | acquire_action_ref      | |
| `key_part+0x18`     | u32                                       | popup_desc_kr_ref       | |
| `key_part+0x1C`     | u32                                       | exchange_info_kr_ref    | |
| `key_part+0x20`     | End Part                                  | end_part                | |

### Enchant Part (variable: 380 bytes + entries)

| Offset                     | Type             | Field                             | Notes |
| -------------------------- | ---------------- | --------------------------------- | ----- |
| `+0x00`                    | u32              | block_key                         | Equals `key` in every block that has the part |
| `+0x04`                    | bytes[343]       | unknown_04                        | |
| `+0x15B`                   | u32              | unknown_15b                       | Entry count, `1` to `5` on client 1096 |
| `+0x15F`                   | u32[unknown_15b] | unknown_15b_entries               | Hashes such as `3590672209` |
| `unknown_15b_entries+0x00` | bytes[29]        | unknown_after_unknown_15b_entries | |

### End Part (variable: 5 bytes + entries)

| Offset  | Type                        | Field                  | Notes |
| ------- | --------------------------- | ---------------------- | ----- |
| `+0x00` | u8                          | marketable             | |
| `+0x01` | u32                         | cash_product_key_count | |
| `+0x05` | u16[cash_product_key_count] | cash_product_keys      | |

## Picking the Layout

No header field names the layout. The browser tries the layouts in client order
on up to 256 base blocks spread over the file and keeps the first that reads all
of them. A layout reads a block when its walk ends at the last byte. A few blocks
are not enough, since neighbouring layouts can differ in the entries of one list
that few blocks fill. On about 3,000 sampled blocks of every client from 1790 to
3561, exactly one layout reads them all.

## Class Array Field Matches

Client 1784 and client 3473 share 45,896 base items. The fields named in
Layout 29 hold the client 3473 value on that many of them:

| Field | Equal | Notes |
| ----- | ----: | ----- |
| `item_type`, `category`, `grade`, `equip_type`, `is_weapon` to `is_two_handed`, `enchant_fail_type` | 98.1% to 99.8% | |
| `equip_slot` | 99.3% | Counting `32` (no slot) as equal to `46` |
| `item_material`, `stackable`, `do_apply_directly`, `expiration_minutes`, `vested_type`, `family_bound`, `for_trade`, `trade_type`, `servant_kinds` | 98.6% to 100% | |
| `weight` | 59.7% | 12,703 more store a tenth of the client 3473 value and 2,389 a thousandth; the field sits where 2016 order puts `_weight` |
| `class_mask` | 42.4% | 23,703 store all 64 bits where client 3473 sets one bit per class it knows |
| `required_level`, `max_level`, `life_exp_type`, `life_min_level` | 99.9% to 100% | |
| `is_removable`, `item_access_level`, `is_dropable`, `is_navigation`, `is_exchange_item` | 98.2% to 100% | Message Tail fields in Layout 57 |
| `buy_price`, `sell_price` | 96.3%, 99.4% | |
| `contents_event_type` | 7,908 of the 7,986 items with an event | `125` for none, `171` on client 3473 |
| `contents_event_param1`, `contents_event_param2`, `contents_event_param3` | 97.7% to 99.5% | |
| `commerce_type`, `item_action_number`, `hide_from_note`, `is_cash`, `is_enchantable`, `is_term`, `guild_stock_level`, `dyeable`, `is_target_alive`, `character_id`, `repair_endurance_count` | 96.2% to 100% | |
| `personal_trade`, `is_client_use`, `node_free_trade`, `has_class_skills` | 100% | |
| `max_durability` | 85.8% | |
| `market_category`, `market_sub_category` | 95.3%, 94.3% | |
| `skill_keys` | 11,166 of the 11,297 items with a `skill_key_1` | The key sits at every class type the item allows |
| `name_kr`, `icon` | 87.2%, 92.1% | |
| `marketable`, `karma_type`, `barter_type`, `family_inventory` | 96.1% to 100% | Icon Tail and Message Tail fields in Layout 57 |

`repair_price` and `special_event_type` were counted against client 3483
instead. Client 1784 and client 3483 share 41,408 base items, and
`repair_price` holds the client 3483 value on 41,403 of them (6,194 of the 6,195 with a repair price; item 16142 is `0` on
client 1784 and `1100` on client 3483). The decompiled version 1784 server code reads
it into the row field its `Item_Table` loader fills from `RepairPrice`.
`special_event_type` holds the value of Layout 57's u16 after
`class_skills` on all 41,408 shared base items (all 52 that are not `0`,
values `1` to `4`); the same code reads it as a u16 into the row field
filled from `SpecialEventType`.

`enchant_key` holds the client 3483 key on 41,264 of the 41,408 shared base
items. On client 1784, 16,288 base blocks set it, every value is a key of that
client's `enchantstaticstatus.dbss` (3,170 of its 3,934 keys), and all 58,815
higher-level blocks repeat the key of their base block.

`enhancement_group`, `enhancement_type`, `is_notice_world_market`,
`life_equip_type`, `life_restrict_type` and `crystal_group` match no Layout 29
offset. For `crystal_group`, no offset holds the client 3483 group of more than 70
of the 219 shared crystals. Client 1784 has no `item_type` 20 (Life Skill gear)
items, so the browser gives every row of Layouts 1 to 55 the values Layout 57 stores on
items that are not Life Skill gear (`life_equip_type` `37`,
`life_restrict_type` `15`).

`cron_enchant_control` and `max_register_count_for_world_market` sit in Key Part. In a sample of 2,210
base items clients 1784 and 3483 share, the first holds the client 3483 value on
all of them (`1` on 112) and the second on 2,119.

The `Item_Table` developer sheets of client 1784 hold 42,548 of the base items
of client 1784 and 44,710 of client 3537. The fields below equal their column
on that many of them:

| Field | Column | Client 1784 | Client 3537 |
| ----- | ------ | ----------: | ----------: |
| `buy_price` | `OriginalPrice` | 42,398 | 43,426 |
| `sell_price` | `SellPriceToNpc` | 42,523 | 44,520 |
| `weight` | `Weight` | 41,369 | 42,374 |
| `is_cash` | `IsCash` | 42,547 | 43,267 |
| `guild_stock_level` | `isGuildStockable` | 42,534 | 44,709 |
| `is_removable` | `IsRemovable` | 42,545 | 44,659 |
| `for_trade` | `IsForTrade` | 42,548 | 44,710 |
| `personal_trade` | `IsPersonalTrade` | 42,548 | 44,710 |

The Notes of Block and Tail name the `Item_Table` column of each field
that equals one. The fields I named from such a column are in
Fields Named From the 1784 Sheet, with the counts.
Tail `season_item_type` is the `SeasonItemType` column (After the Icon).

## Class Arrays on Older Clients

### Class and Servant Flags

Up to client 1261 the Item Head has a byte per class type and per servant kind in
place of the two masks. The browser packs them into `class_mask` and
`servant_kinds`, bit N for entry N. An item with all 32 class bytes set is for
all classes, so it gets a mask with all 64 bits set, as client 1784 stores it.

### Second Skill Keys

`second_skill_keys` (clients 1164 to 1246 and 2151 to 2192) holds the later `skill_key_2`. On client 1192
eight base items have one. Seven of them store the same pair of keys on client
3387 (844, 9692 to 9694 and 750118 to 750120), and item 65495 has no skill key there.

### No Contents Event

An item without a contents event stores the number of contents event types of its
client. That number grew from `77` on client 1096 to `125` on client 1784 and `171`
on client 3473. The browser takes the highest `contents_event_type` of the file as
"no event" when it is `77` or more.

### Fields the Older Blocks Do Not Have

`max_durability` is `0` on items without durability up to client 1211. Up to
client 1292 there is no `family_inventory`. The browser shows no enhancement type
up to client 2438 and no crystal group up to client 2081, which do not store them.
On clients 2444 to 2492 `enhancement_type` is `0` in every sampled block.

## Key Packing

```text
key = (enchant_level << 24) | item_id
```

| Field         | Bits   | Observed range |
| ------------- | ------ | -------------- |
| enchant_level | 31..24 | 0-25           |
| item_id       | 23..0  | 1-1,000,827 (1-1,000,841 after 2026-09-27) |

The low 24 bits are confirmed item IDs: 69,292 of them match a name in
`languagedata_en.loc`. The high byte is the enhancement level. Every item has
one record per level from `0` up to its maximum, with no gaps, and the maximum
matches the item's enhancement range in game. Level `0` is the base item, which
is all the icon index needs. Earlier versions of this doc called the field
`key_variant`, because 25 looked wider than BDO's enhancement range.

Per-item maximum on the 2026-09-27 client, checked in game (2026-09-28):

| Max | Items  | Example                                   | In game                     |
| --- | ------ | ----------------------------------------- | --------------------------- |
| 0   | 60,873 | Non-enhanceable items                     | -                           |
| 1   | 4,147  | Basteer Longsword (10011); 4,093 of them are Pearl Shop outfit tops (`09_Cash/01_Equip/03_Upperbody` icons) | Basteer: enhanceable, "※ Enhancement is available by using only Black Stone (Basteer)."; the level count is not shown |
| 2   | 2      | Sealed Spirit's Earring (11826)           | +1 to +2                    |
| 3   | 4      | Tears of the Wind Necklace (11654)        | +1 to +3                    |
| 5   | 251    | Deboreka Earring (11882), Sicil's Necklace (11625) | +1 to +5 (PRI to PEN) |
| 7   | 50     | Ultimate Basteer Longsword (10070)        | +1 to +7                    |
| 10  | 518    | Kharazad Necklace (11697), Sovereign Scythe (747402) | +1 to +10        |
| 15  | 105    | Adventurer's Longsword (10073)            | +1 to +15                   |
| 20  | 4,167  | Kzarka Gauntlet (11210), Blackstar Greatsword (731101) | +1 to +15, then PRI to PEN |
| 25  | 167    | Tuvala Helmet (695105), Tuvala Noble Sword (695135) | +1 to +15, PRI to PEN, then VI to X |

## Header Values

What the values of `grade`, `item_type`, `equip_type`, `equip_slot` and
`stackable` in the Block header stand for.

### `grade`

The colour the game draws the item name in. The colours are the ones
`PAGlobalFunc_SetItemTextColorByItemGrade` in the client Lua
(`include/global_util`) sets, in this order; the same file wraps a name in
the grade's `<PAColor>` tag for text. Grade 5 purple is confirmed in game.
Other tables read the grade from the `ITEM_GRADE` lookup index. Counts are
base items on client 3458.

| Value | Colour       | Example                         | Base items |
| ----: | ------------ | ------------------------------- | ---------: |
| 0     | `0xFFC4C4C4` | Memory Fragment                 | 7,334      |
| 1     | `0xFF83A543` | Faint Dream Box                 | 4,182      |
| 2     | `0xFF438DCC` | Caphras Stone                   | 6,904      |
| 3     | `0xFFF5BA3A` | Kzarka Longsword, Cron Stone    | 17,155     |
| 4     | `0xFFD05D48` | Blackstar Longsword, Black Stone | 34,433    |
| 5     | `0xFFA070EF` | Sovereign Longsword, Kharazad Earring | 276  |

### `item_type`

`EItemType`, which selects the tooltip label. The names are
`CppEnums.ItemType` (`include/global_define_cpp_enum`), which ends at 11; the
labels are the ones `panel_tooltip_item` picks per value, and every value
without a branch shows General.

| Value | Name         | Tooltip label       | Base items (client 3464) | Examples |
| ----: | ------------ | ------------------- | -----------------------: | -------- |
| 0     | Normal       | General             | 6,233  | |
| 1     | Equip        | Equipment           | 29,918 | |
| 2     | Skill        | Consumable          | 13,289 | |
| 3     | Tent         | Holding Tool        | 279    | |
| 4     | Installation | Installable Object  | 3,603  | |
| 5     | Jewel        | Socket Item         | 565    | |
| 6     | CannonBall   | Cannonball          | 22     | |
| 7     | Mapae        | License             | 246    | |
| 8     | Material     | Crafting Material   | 1,622  | |
| 9     | Interaction  | Enter Area          | 0      | |
| 10    | ContentsEvent | Special Items      | 13,344 | |
| 11    | ToVehicle    | General             | 28     | Ship Repair Kit, Wagon Repair Kit, Dried Briar |
| 12    |              | General             | 11     | [Guild] Ship License: Galley |
| 13    |              | General             | 4      | [Guild] Arrow for Hwacha |
| 14    |              | General             | 4      | [Guild] Oil for Flame Tower |
| 16    |              | General             | 12     | Bloodstorm Black Stone, [Event] Light Aura |
| 17    |              | General             | 494    | Lyngbakr's Scale, Sunset Coral Essence |
| 18    |              | General             | 224    | Viola, Reed, Radish |
| 19    |              | General             | 32     | Wild Berry, Tomato, Olive |
| 20    | LifeEquip    | Life Skill Gear     | 283    | Loggia Lumbering Axe, Loggia Cook's Clothes, Manos Ring, Venia Knot |

General is the tooltip's fallback; a trade good (`isForJustTrade()`) shows
General/Trade Item before the value 20 branch is reached. 20 is
`__eItemType_LifeEquip`, a global the Lua uses without setting: the tooltip
prefixes PRI to PEN to the name of an item above level 15 when its type is
`__eItemType_Equip` or `__eItemType_LifeEquip`, and the search window
(`panel_window_totalsearch_1`) makes the same check as `getItemType() == 1
or getItemType() == 20`. The 283 type 20 items on client 3464 are the gear
of the equipment window's Life Skill tab: gathering tools, life skill
clothes and tools, accessories, Alchemy Stones of Life, artifacts, knots and
orbs. They store `equip_type` `0` and no `equip_slot`; their slot comes
from `life_equip_type` and `life_restrict_type` after the icon, see After
the icon. Every one of the 3,603 `Installation` items and the 279 `Tent`
items names a placed character.

### `equip_type`

The type the item tooltip names after "Equipment": `panel_tooltip_item`
passes `getEquipType()` to `PaGlobalFunc_Util_ClassEquipParts`
(`include/global_util_ui`), which maps it to a slot label. On client 3464
the values it lists match the slots the items store, except `43`: the Lua
labels it Matchlock, and its four items, such as Bird-Hunting Matchlock, go
in slot 0.

| `equip_type` | Lua labels | `equip_slot` | Examples |
| ------------ | ---------- | ------------ | -------- |
| 1, 2, 3, 6, 28, 29, 31, 63, 65, 67, 73, 78, 80, 83, 86, 88, 89, 93, 96, 97, 100, 109, 112, 114, 116 | main weapon | 0 | Basteer Longsword (1), Arsha's Kriegsmesser IV (63) |
| 8, 32, 33, 34, 36, 37, 55, 56, 66, 70, 74, 79, 81, 87, 90, 94, 98, 99, 108, 110, 113, 115, 117 | sub-weapon | 1 | Sovereign Kunai (55) |
| 9, 11, 12, 13 | upper body, gloves, boots, helm | 3, 4, 5, 6 | Golden Crow Armor, Tuvala Helmet |
| 15, 16, 17, 18 | necklace, ring, earring, belt | 7, 8, 10, 12 | Kharazad Necklace, Young Crow Ring, Young Crow Earring, Young Crow Belt |
| 22, 24, 25, 26 | avatar chest, gloves, boots, helm | 14, 15, 16, 17 | Outfits |
| 30, 35, 38 to 41 | avatar weapons, underwear, face decorations | 18 to 23 | |
| 44, 59, 48, 53 | fishing rod, float, harpoon, matchlock | 40, 41, 42, 43 | Thin Harpoon (48), Verti Matchlock (53) |
| 46, 54, 57, 58, 72, 92 | gathering tool, alchemy stone, awakening weapon and its outfit, Adventurer's Tome, artifact | 2, 27, 29, 30, 31, 32 | |

`PaGlobalFunc_Equipment_All_AccSlotNo` (`panel_window_equipment_all_3`)
picks the first or second ring, earring or artifact slot for types `16`,
`17` and `92`; the items store only the first (8, 10 and 32; no base item
stores 9, 11 or 33 on client 3464). Equipment (`item_type` 1) always
stores a non-zero type and a slot, and every other item stores `0` and the slot
count (29,918 and 40,295 base items on client 3464).

The client Lua has no name per value. For main and sub-weapons the Central
Market menu has one: on client 3464 every listed item of a weapon type stores
the same `market_category` / `market_sub_category` pair, each type its own,
and LOC type 44 names the pair under `str_id1` / `str_id2`. The in-game menu
lists the same names in the same order (checked 2026-10-14), with no "All"
entry. About 15 of the 90 to 180 items of a main weapon type are listed, so
the browser takes the pair from the listed items of a type and names every
item of that type with it. Sub-weapon type 118 (Hexround) is listed there but
missing from the `PaGlobalFunc_Util_ClassEquipParts` values above.

| Category | `equip_type` and subcategory (client 3464) |
| -------- | ------------------------------------------ |
| 1, Main Weapon | 1 Longsword (1), 31 Longbow (2), 28 Amulet (3), 29 Axe (4), 2 Shortsword (5), 3 Blade (6), 6 Staff (7), 63 Kriegsmesser (8), 65 Gauntlet (9), 67 Crescent Pendulum (10), 73 Crossbow (11), 78 Florang (12), 83 Battle Axe (13), 80 Shamshir (14), 86 Morning Star (15), 88 Kyve (16), 89 Serenaca (17), 93 Slayer (18), 97 Swallowtail Fan (19), 96 Foxspirit Charm (20), 100 Hammers (21), 109 Hwando (22), 112 Revolvers (23), 114 Power Pole (24), 116 Sacramentum (25) |
| 5, Sub-weapon | 8 Shield (1), 32 Dagger (2), 33 Talisman (3), 34 Ornamental Knot (4), 37 Trinket (5), 36 Horn Bow (6), 55 Kunai (7), 56 Shuriken (8), 66 Vambrace (9), 70 Noble Sword (10), 74 Ra'ghon (11), 79 Vitclari (12), 81 Haladie (13), 87 Quoratum (14), 90 Mareca (15), 94 Shard (16), 99 Do Stave (17), 98 Binyeo Knife (18), 108 Gravity Cores (19), 110 Gombangdae (20), 113 Shotgun (21), 115 Gourd Bottle (22), 117 Clavis (23), 118 Hexround (24) |

Other types add nothing to the slot: armour and accessory types sit in their
slot's subcategory (Armor, Accessories), outfits spread over the Pearl Item
menu, and all awakening weapons share type `57`.

### `equip_slot`

`__eEquipSlotNo`, the slot `ToClient_getEquipmentItem` and the servant's
`getEquipItem` take in `panel_tooltip_item`. `CppEnums.EquipSlotNo` in
`include/global_define_cpp_enum` numbers `rightHand` (0) to `artifact2`
(33), the life tools `Axe` (34) to `Pickaxe` (39) and `Fishing` (40), then
ends with `Hunting = 41` and a count of 42. The client is past that list:
items store 41 to 46, and `CppEnums.SlotNoIdToString` labels 12 slots from
`__eEquipSlotNoAxe` to `__eEquipSlotNoTemp`, in that order. The numbers 41 to
45 follow from the items and from `equip_type` above: floats store 41
(type 59, `LUA_LIFEEQUIP_TOOLTIP_08`), harpoons 42, matchlocks 43, sniper
rifles 44, and the Lil' Otter and Lil' Papu carriers 45 (`__eEquipSlotNoTemp`,
labelled `LUA_EQUIPMENT_AVATAR_BACK`, Accessory (Back)). Every item that goes
in no slot stores the slot count: 46, and 47 from client 3561 on, which added a
slot 46 no item uses yet. The parser gives `47` for no slot in every layout. The numbers of slots 41 to
45 are our reading from those items, not from a client table: the client
lists no number for them.

The browser shows the `SlotNoIdToString` label in the app language (LOC type
37, see [stringtable.bss](../bss/stringtable_bss.md)). Slots 24 to 26 are not in that
table and use `CppEnums.EquipSlotNoString` instead.

The bytes at `+0x10` are the extended slots, filled up with the slot count: the
tooltip reads them with `getExtendedSlotCount()` and `getExtendedSlotIndex()`,
skips entries equal to the count, and prints "Equipped on: {selfSlotNo}
{extendedSlotString}" (`PANEL_TOOLTIP_EQUIP_EXTENDEDSLOT`). They are set in
3,770 base items on client 3464, always from the first byte: outfits in slot
14 list 15, 16 and often 17, the `[Agent]` armour sets in slot 3, such as
[Agent] Shroud Knight Armor, list 4, 5 and 6, and Ashen Crow Horse Gear (14)
lists 15, 16 and 17.

Servant gear stores the same slot numbers with other meanings (a barding in
3, a wagon wheel in 4). `servant_kinds` says which servants use the item; on
client 3464 it is set on all 927 base items with `class_mask` `0` and an
`equip_slot`, and `0` on all other equipment. The stable dialog
(`panel_dialog_servantinfo_all_2`, `GetItemEquipServantType`) tests the kinds
in the order of the table below and takes the first group that matches; its
`_SERVANT_KIND_TYPESTRING` (`panel_dialog_servantinfo_all`) labels the slots
per group. The labels below are its English LOC texts.

| Group | `ServantKind` values | Slot labels |
| ----- | -------------------- | ----------- |
| Wagon | 4, 5, 12, 18 | 3 Frame, 4 Wheel, 5 Flag, 6 Emblem, 13 Lamp, 25 Cover, and Costume versions in 14, 15, 16, 17 and 26 |
| Horse | 0, 1, 2, 9, 29 | 3 Barding, 4 Saddle, 5 Stirrups, 6 Champron, 12 Horseshoe, and Costume versions in 14 to 17 |
| Elephant | 3, 13 | 3 Elephant Armor, 4 Saddle, 5 Stirrups, 6 Elephant Mask, 12 Horseshoe, the same in 14 to 17 (`LUA_VEHICLEINFO_ELEPHANT_SLOTNO*`) |
| Ocean ship | 10, 14, 15, 20 to 28 | 3 Plating, 4 Figurehead, 5 Cannon, 6 Ornament, 7 Fishing Rod, 12 Sea Crystal, 25 Sail, and 14, 15, 16, 26 as 3, 4, 5, 25 |
| Boat | 6, 11 | 3 Hull, 4 Prow, 5 Cargo Container, 6 Totem, 25 Ornament, and 14, 15, 16, 26 as 3, 4, 5, 25 |
| Camping tent | 16 | 3 Container, 4 Anvil, 5 Shop, 6 Appearance, 7 Move to Residence (camp window, `RESOURCE` sheet) |

The item names agree with every group's labels, with one exception: the
client table has the horse costume saddle and stirrups the other way round
(15 Stirrups, 16 Saddle), but all 28 horse items in slot 15 are saddles
(Orzekel Saddle) and all 28 in 16 are stirrups. The browser follows the
items. Two older client tables disagree with the items in more places and
are not used: the tooltip's `servantKindTypeString` (`panel_tooltip_item`)
calls wagon slot 25 Frame and Carrack slot 5 Sail, and the ship window
(`panel_window_shipinfo_all`) labels ocean ship slot 25 Decor
(`LUA_VEHICLEINFO_SHIP_OCEAN_INDEX4`, Korean `장식`). Ocean ship slot 12
holds 333 items on client 3464: sea crystals, Ebenruth's Nol and 36 Sailor
Contract items (Epheria, Frigate and Galley sailors). Both client tables call
it Sea Crystal.

Personal Battle Ship (17) is in no group, but every item that allows it also
allows an ocean ship kind. `GetItemEquipServantType` has no camping tent
group: the item tooltip handles the tent as its own servant type
(`__eServantTypeCampingTent`), comparing an item with
`isServantTypeUsable(servantKind)` and the tent's `getEquipItem(slot)`. The
camp window (`panel_window_camp_all`, `_menuStr`) labels those slots, and
the 15 kind 16 items on client 3464 fit them: containers and storage in 3,
anvils in 4, shops in 5, tents in 6 and Star of Nostos, a teleport item, in
7. The browser tests kind 16 after the dialog's groups.

### `stackable`

`1` on 14,708 of the 70,213 base items on client 3464. The client's item
slot (`global_util_ui_slot`) draws an item's stack count when
`isStackableXXX()` is true. The flag fits the item kinds:

- `0` on every equipment item (29,918 base items) and in every block above
  enchant level 0 (98,467).
- `1` on currencies, seals and tokens, Black Stone, Memory Fragment, Caphras
  Stone, ores and logs, HP Potion (Beginner) and Balacs Lunchbox.
- `0` on fish sold to Trade Managers, such as Requiem Shark and all 109
  trade goods of trade type 4; `1` on trade goods such as Coal Dust Pouch.
calpheonlabs names `+0x43` "isStackable" and `+0x44` "appliesDirectly"; the
2016 client has `_isStackableXXX` and `_doApplyDirectly` there (see Field
Names).

## Equip Type Bytes

`equip_type` and the eight bytes after it are one structure, which
[`skillsimply.dbss`](skillsimply_dbss.md), [`skilltype.dbss`](skilltype_dbss.md),
[`buff.dbss`](buff_dbss.md) and [`buffsimply.bss`](../bss/buffsimply_bss.md)
store too. Checked in the game code of client 1784: only the type number is
data. The sheet loaders read it and fill the other eight bytes from a fixed
table in the code, so a type has the same bytes in every table. On clients
1784, 3242 and 3561 each type holds one set of bytes per table, and every
type two tables share holds the same set, with one exception below.

| Byte | Field                | Name from |
| ---: | -------------------- | --------- |
| 0    | `equip_type`         | 2016 `_value` |
| 1    | `is_weapon`          | 2016 `_isWeapon` |
| 2    | `is_sub_weapon`      | 2016 `_isSubWeapon`, `isSubWeapon` in the client Lua |
| 3    | `is_extractable`     | 2016 `_isExtractable`, `isExtractable` in the client Lua. On client 1784 the function behind it returns this byte |
| 4    | `is_use_avatar_mesh` | 2016 `_isUseAvatarMesh` |
| 5    | `range_type`         | 2016 `_rangeType` |
| 6    | `is_two_handed`      | 2016 `_isTwoHanded` |
| 7    | `equip_slot`         | 2016 `_equipSlotNo`, see `equip_slot` in Header Values |
| 8    | `enchant_fail_type`  | 2016 `_enchantFailType` |

The 2016 names are the members of `gc::ItemEquipType`, matched by position.
Type `0` is `00 00 00 00 00 02 00 20 02` on client 1784 and type `1`, the
longsword, `01 01 00 01 01 00 00 00 00`. Byte 7 of type `0` is the slot
count: `0x20` up to client 1784, `0x22` from 1790, `0x2D` from 2302, `0x2E`
from 2601 and `0x2F` from 3561. Six types changed between clients 1784 and
3561. Fishing rods (`44`), harpoons (`48`), matchlocks (`53`), floats (`59`) and
sniper rifles (`77`) moved to slots of their own and lost `is_weapon` or
`is_sub_weapon`, and type `49` lost `is_weapon`.

The table writes every byte of type `0` but `is_use_avatar_mesh`. In
`buff.dbss` and `skilltype.dbss` that byte keeps the value of the last row
with another type, so on their type `0` rows it means nothing. The other
tables store `0` there.

## Before the Name

From `+0xD4` (plus `sub_type_count`) to the icon, a Layout 57 block is a
fixed sequence of counted lists and strings: the two lists of the Class Skill
Block, then Key Part. Key Part starts at `+0xCC` when `has_class_skills` is `0`.

This walk reaches the name and the icon in all 168,680 blocks on client 3464,
and gives the same `enchant_key`, `name_kr` and icon as reading backwards
from the icon in every block, which is how the browser found them before.
calpheonlabs reads this region as four layouts (one list of 5-byte entries
and a u32 list, two lists of 5-byte entries, or two lists with one or four
bytes between them). On client 3464 those are this one layout: the two-list
layouts are blocks whose first list is empty and second is not, and the
"one byte" and "four bytes" between the lists are the `sub_types` entries
of mount and ship gear, which moved the whole header.

## Placed or Summoned Character

`character_id` sits in the fixed numeric part, at `+0xAA` plus `sub_type_count`: in every block, at every level, the first string's prefix starts at `+0xF2` (242) or later (client 3458), and every block is at least 693 bytes long.

| Measure (level-0 blocks)                         | Value |
| ------------------------------------------------ | ----: |
| Characters named by at least one item            | 5,095 |
| ... that have a `characterobject.dbss` record    | 3,960 |
| ... named by exactly one item (kept as a link)   | 5,090 |
| Characters named by more than one item           |     5 |

Measured before the 2026-09-27 update. After it, 5,103 characters are named by at least one item, still 5 by more than one, so 5,098 are kept as links.

All 5,095 are `characterstatic.dbss` IDs; the ones without an object record are mostly pets.

Examples: `58001` Strong Fence Garden (item) → `2001` Strong Fence Garden; `820908` Truffle Mushroom Hypha → `1436` Truffle Mushroom Crop; `860014` [Pet] Striped Cat (Tier 3) → `9425` Cat. Of the 3,960 object links, 2,961 have identical item and character names; the rest pair a seed with its crop or a `[Guild]` item with its structure.

The counts above include character `1`, which 120 unrelated items seemed to name: those are the mount and ship gear read without their `sub_types` entries (see Block). Read past them, no item names character `1`. On client 3464, 5,112 characters are named by at least one item and 4 by more than one. The browser keeps only characters named by exactly one item.

## Soul Collectors

Marni's Stones are soul collectors: `CppEnums.ContentsEventType` `59` is
`ContentsType_SoulCollect`, and on client 3474 105 base items store it. The
Where Used panel (`panel_whereuseitemdirection.luac`) reads the item's
`_contentsEventParam1` into `currentMonsterGroupKey` and counts the stones in
the inventory with the same `monsterGroupKey`, and how many of them are full
(`getSoulCollectorCount()` against `getSoulCollectorMaxCount()`).

That key is the `character_group` of
[`characterstatic.dbss`](characterstatic_dbss.md#character-group), the key
the quest condition `killMonsterGroup` takes, and not a group key of
[`monstergroup.dbss`](monstergroup_dbss.md). The 105 items store 38 values
from `60` to `186`, all outside that file's keys `1` to `36`, and each one is
a `character_group` whose members are the monsters the item names. A zone has
a different key in each set: Bashim is character group `70` and monster group
`11`, Protty Cave `107` and `33`, Sycraia Upper Zone `108` and `34`.

`contents_event_param2` is the kill count: it equals the count on the item
description's Target line on 85 of the 105 items (Great Marni's Stone
(Sycraia Upper Zone) `970017` stores `10000`, "Target: Sycraia Ruins Upper
Zone monsters x10,000"). The 19 test copies named `... QA` store `100` with
the description of the live stone, and Marni's Stone (Mediah Golem) `40359`
stores `200` against "x100".

The values on client 3474, with the first three members of each group by
name:

| Group | Items                                        | Example item                                       | Group members (client 3474)                                                           |
| ----: | -------------------------------------------- | -------------------------------------------------- | ------------------------------------------------------------------------------------- |
|    60 | `40382`                                      | Experimental Marni's Stone                         | Abandoned Iron Mine Supervisor, Imp Work Supervisor, Khuruto Chaser (16 rows)         |
|    65 | `40359`                                      | Marni's Stone (Mediah Golem)                       | Gravestone Golem, Stone Golem, Wilderness Golem (6 rows)                              |
|    70 | `40351`, `40352`, `40584`, `40622`           | Marni's Stone (Bashim)                             | Khala Commanding Officer, Khala Elite Combatant, Khala Reinforced Thrower (12 rows)   |
|    71 | `40364`, `40365`, `40590`, `40628`           | Marni's Stone (Basilisk)                           | Basilisk Ambusher, Basilisk Petrifier, Basilisk Statue (8 rows)                       |
|    72 | `40353`, `40354`, `40585`, `40623`           | Marni's Stone (Cadry)                              | Cadry Armored Fighter, Cadry Black Mage, Cadry Chief Gatekeeper (15 rows)             |
|    73 | `40366`, `40367`, `40591`, `40629`           | Marni's Stone (Centaurus)                          | Centaurus, Centaurus Axeman, Centaurus Hunter (5 rows)                                |
|    74 | `40672`, `40673`                             | Marni's Stone (Stone Waragon)                      | Colossal Stone Waragon, Stone Mutant Waragon, Stone Waragon (4 rows)                  |
|    75 | `40357`, `40358`, `40587`, `40625`           | Marni's Stone (Desert Fogan)                       | Desert Fogan Chief Gatekeeper, Desert Fogan Fighter, Desert Fogan Hoppity (8 rows)    |
|    76 | `40362`, `40363`, `40589`, `40627`           | Marni's Stone (Crescent Shrine)                    | Crescent Chief Gatekeeper, Crescent Follower, Crescent Guardian (14 rows)             |
|    77 | `40355`, `40356`, `40586`, `40624`           | Marni's Stone (Desert Naga)                        | Desert Naga Chief Gatekeeper, Desert Naga Combat Monk, Desert Naga Combatant (6 rows) |
|    78 | `40360`, `40361`, `40588`, `40626`           | Marni's Stone (Gahaz Bandits)                      | Sandstorm Assassin, Sandstorm Elite, Sandstorm Plunderer (8 rows)                     |
|    80 | `40372`, `40373`                             | Marni's Stone (Aakman Temple)                      | Aakman Airbender, Aakman Elite Guardian, Aakman Elite Watcher (14 rows)               |
|    81 | `40368`, `40369`, `40592`, `40630`           | Marni's Stone (Roud Sulfur Mine)                   | Lava Devourer, Lava Fafalun, Lava Faolun (19 rows)                                    |
|    82 | `40374`, `40375`                             | Marni's Stone (Hystria)                            | Elten, Kalqueesh, Tanco (16 rows)                                                     |
|    83 | `40370`, `40371`, `40593`, `40631`           | Marni's Stone (Pila Ku)                            | Caphras's Follower, Dark Eyes Warder, Executioner (15 rows)                           |
|    85 | `40380`, `40381`                             | Marni's Stone (Mirumok)                            | Degraded Old Tree Treant, Degraded Ruins Tree Treant, Mirumok (11 rows)               |
|    86 | `40378`, `40379`, `40594`, `40632`, `66932`  | Marni's Stone (Manshaum)                           | Manshaum Fighter, Manshaum Great Warrior, Manshaum Hunter (6 rows)                    |
|    87 | `40376`, `40377`                             | Marni's Stone (Navarn Steppe)                      | Baby Belladonna Elephant, Belladonna Elephant, Black Leopard (10 rows)                |
|    91 | `40596`, `40634`, `40676`, `40677`           | Great Marni's Stone (Polly's Forest)               | Cloudy Rain Mushroom, Cotton Bubble Mushroom, Mushroom 3 (10 rows)                    |
|    92 | `40595`, `40633`, `40674`, `40675`           | Great Marni's Stone (Fadus)                        | Fadus Archer, Fadus Challenger, Fadus Dual Wielder (7 rows)                           |
|    93 | `40402`, `40403`, `40597`, `40635`, `66933`  | Marni's Stone (Forest Ronaros)                     | Forest Ronaros Catcher, Forest Ronaros Guardian, Forest Ronaros Marksman (6 rows)     |
|    99 | `40516`, `40599`, `40637`, `66935`           | Marni's Stone (Kagtum)                             | Blood Wolf, Frenzied Kagtum, Kagtum Chaser (9 rows)                                   |
|   100 | `40518`                                      | Marni's Stone (Sherekhan Necropolis - Night)       | Belcadas, Federik, Garud (5 rows)                                                     |
|   101 | `40519`, `40598`, `40636`, `66285`, `66934`  | Marni's Stone (Tshira Ruins)                       | Grove Keeper, Leaf Keeper, Leaf Spider (10 rows)                                      |
|   104 | `40517`, `40600`, `40638`, `66284`, `66936`  | Marni's Stone (Sherekhan Necropolis - Day)         | Belcadas, Federik, Garud (5 rows)                                                     |
|   107 | `40552`, `40553`, `40602`, `40640`           | Marni's Stone (Protty Cave)                        | Kaz Protty, Protty, Sid Protty (10 rows)                                              |
|   108 | `40554`, `40555`, `40601`, `40639`, `970017` | Marni's Stone (Sycraia Upper Zone)                 | Damaged Kureba, Damaged Lykin, Damaged Pirash (7 rows)                                |
|   121 | `40679`                                      | Marni's Stone (Altar of Blood I)                   | Abandoned Iron Mine Executor, Agrakhan, Ahib Griffon (33 rows)                        |
|   134 | `66288`                                      | Rumbling Marni's Stone (Blade)                     | Ahib Beast Trainer, Ahib Condemner, Ahib Dark Champion (70 rows)                      |
|   147 | `65915`                                      | Elvia Marni's Stone (Orc Camp)                     | Fairy of Light, Firewood Orc, Long Red Orc (16 rows)                                  |
|   148 | `65913`                                      | Elvia Marni's Stone (Glish Swamp - Swamp Naga)     | Swamp Naga, Swamp Naga Apprentice Axeman, Swamp Naga Apprentice Spearman (11 rows)    |
|   149 | `65912`                                      | Elvia Marni's Stone (Southern Swamp - Swamp Fogan) | Big Swamp Fogan, Small Swamp Fogan, Swamp Fogan (16 rows)                             |
|   150 | `65916`                                      | Elvia Marni's Stone (Bloody Monastery)             | Crimson Bell, Cultist, Cultist Giant Warrior (17 rows)                                |
|   151 | `65910`                                      | Elvia Marni's Stone (Northern Plain of Serendia)   | Altar Imp, Altar Imp Fighter, Altar Imp Scout (20 rows)                               |
|   152 | `65911`                                      | Elvia Marni's Stone (Biraghi Den)                  | Bandit Archer, Bandit Defense Captain, Bandit Warrior (22 rows)                       |
|   153 | `65914`                                      | Elvia Marni's Stone (Castle Ruins)                 | Al Rhundi, Elite Guard, Elite Infantry (19 rows)                                      |
|   185 | `66287`                                      | Rumbling Marni's Stone (Square)                    | Frost Wolf, Frost-tail Weasel, Snow Leopard (8 rows)                                  |
|   186 | `66286`                                      | Rumbling Marni's Stone (Triangle)                  | Grass Rhino, Shadow Lion, Shadow Wolf (9 rows)                                        |

The stones that name a zone match the group by monster name (Kagtum, Fadus,
Cadry). The others match by their description: the Rumbling stones target
"<Wild> monsters ... in Everfrost" (`185`, snowfield animals), "in Narcion"
(`186`), "Thornwood Forest monsters" (`134`, the Ahib) and the Tshira and
Sherekhan monsters (`101`, `104`). Altar of Blood I targets the Savage,
Detest, Elusion and Desire stages; group `121` holds the Dark Rift bosses
(Giath, Biraghi, Dastard Bheg, Korean labels ending in `_어둠의틈`). Sherekhan has one
group by day (`104`) and one by night (`100`), each with its own five
character keys. Group `60` is the Abandoned Iron Mine of the Experimental
Marni's Stone.

No client file names the character groups. The Event Param 1 column
shows a soul collector's `contents_event_param1` as the group key and the
distinct names of its characters from the `CHARACTER_GROUP_MEMBERS` lookup
index (`70: Khala Commanding Officer, ...`, three names and a hoverable
`... (+N)`), and `contents_event_param1_text` keeps every name for search and
CSV export. Event Param 2 shows the kill count.

## Contents Event

The Use Event column names `contents_event_type` with the
`CppEnums.ContentsEventType` member (`59 SoulCollect`), from
`global_define_cpp_enum.luac` on client 3474 without the `ContentsType_`
prefix (`_dbss/itemenchant/contents_event.py`); `68` to `70` are spelled
`ContenteType_` there. The enum ends at `86` (`MusicIncreaseExp`), so higher
values show as the number. `171`, "does nothing", shows as empty, and so
does a parameter of `0`. On client 3474, 12 of the 55,651 base items with
`171` store a non-zero parameter; the columns show it. Event Param 1 and 2
show the stored numbers for every other event type, whose parameters are not
decoded.

Type `98` (past the enum) grants a Black Spirit's Adventure dice drop group:
`contents_event_param1` is a
[`marblegamediceitemgroup.dbss`](marblegamediceitemgroup_dbss.md) group key
on all 42 base items with the type (client 3482), and the
`MARBLE_DICE_GROUP_ITEMS` lookup index turns the link around for the
marble dice views.

Type `31` (`CustomizedItemBox`) opens a box that gives each character its
own item: `contents_event_param1` is a
[`customizeditem.dbss`](customizeditem_dbss.md) key. On client 3482, 731 of
the 740 distinct values of the 754 base items with the type are keys there.
Event Param 1 shows the key as a link to that record, and the
`CUSTOMIZED_ITEM_BOXES` lookup index turns the link around for the
`customizeditem.dbss` Boxes column.

## Item Mesh Keys

`item_mesh_key` in each Class Entry is the mesh the item uses for that class
type, the key of [`itemeffectchange.dbss`](itemeffectchange_dbss.md). The
list is the 2016 `gc::ItemEnchantStaticStatus` member `_itemMeshKeyList`,
one mesh key per class type. Every enhancement level of an item stores the
same class entries as its base block (client 3482).

| Check (client 3482)                                                   | Result                       |
| --------------------------------------------------------------------- | ---------------------------- |
| `itemeffectchange.dbss` mesh keys that are an `item_mesh_key`          | 471 of 596, on 739 base items |
| Those class entries whose class type matches the class folder of the mesh's level `0` model (`0` `1_phm`, `4` `3_pew`, `24` `7_pvw`, ...) | 1,482 of 1,482, 32 class types |
| Distinct `item_mesh_key` values that are an `Index` of the `Item_Mesh_Table` sheet of the version 1784 server datasheets | 12,124 of 22,859 |
| Class entries naming such a row whose `UseMeshFile` lies in the folder of the entry's class type | 33,959 of 34,947 |

Blackstar Longsword (715001) names mesh `336000` for the Warrior, the
21-level one-handed sword of `itemeffectchange.dbss`. The
`MESH_KEY_ITEMS` lookup index (`build_mesh_key_item_index()` in
`_dbss/itemenchant/parser.py`) maps each mesh key to its base items for the
Items columns of `itemeffectchange.dbss` and
[`itemmeshstaticstatus.bss`](../bss/itemmeshstaticstatus_bss.md), the mesh table:
all 22,859 distinct `item_mesh_key` values of client 3483 are keys there.
Up to client 3381 the index holds the low 16 bits of the key, and
`itemeffectchange.dbss` stores the same half up to client 1784. No client up
to 1784 ships the mesh table.

Servant gear names its mesh in `servant_entries`, one key per servant kind.
On client 3561 the first byte of all 2,944 entries is a kind the block's
`servant_kinds` allows. Layout 29 stores the same keys as arrays:
`servant_mesh_keys` holds the client 3561 key of each kind on all 463 items
clients 1784 and 3561 share that set one, and `class_mesh_keys` the client
3561 class entries on 12,701 of 14,187.

## Block Strings

The strings do not sit at a fixed block offset: 47 distinct offsets were
observed across a 400-block sample. The browser reaches the icon through the
lists before the name (see Before the Name). A block holds at most two ASCII
strings:

| Position | Content                                                        |
| -------- | -------------------------------------------------------------- |
| first    | Icon path, relative to `ui_texture/icon/`                       |
| second   | Optional `second_string` such as `ITEM_BIC_HIT_1`; absent in most blocks, meaning unconfirmed |

The second string is `acquire_action`. The browser walks the lists between the
icon and it, to the last byte of the block.

## Resolving the Icon Path

The PAZ path is the stored value prefixed with `ui_texture/icon/`, matched
case-insensitively:

```text
New_Icon/03_ETC/06_Housing/InHouse_Cultivate_Sea_Clam_01_Wall.dds
  -> ui_texture/icon/new_icon/03_etc/06_housing/inhouse_cultivate_sea_clam_01_wall.dds
```

On client 3464 every icon path ends in `.dds` and all but one begin with
`New_Icon` in some case: item `66022` stores `Item_Icon/00724507.dds`, and
`1000525` stores `New_icon/`. Seven base items (`9707`, `9708`, `9724`,
`9725`, `720707`, `790810`, `810580`) separate some folders with
backslashes, such as `New_Icon/03_ETC\03_Quest_Item/00042393.dds`. The
parser turns backslashes into slashes and collapses doubled slashes, as for
buff icons, so all eight paths name shipped files
(`ui_texture/icon/item_icon/00724507.dds` exists).

Client 3482 adds one path without `.dds`: item `31645` ([이벤트] 페치카)
stores `New_Icon/03_ETC/06_Housing/InHouse_X_DFW_Pechka_01`, and no icon of
that name ships, so the item shows no icon.

## After the Icon

The Icon Tail and Message Tail fields of Block, and the three `messages_kr`
strings between them.

`marketable` matches bdocodex on the 16 items checked above: Kharazad
Necklace, Tuvala Helmet, Basteer Longsword, the coupon, the toadfish and
the Magic Crystal of Infinity (bdocodex: "cannot be processed nor registered
on the Central Market") store `0`; Kzarka, Deboreka, Black Stone, Caphras
Stone and Balacs Lunchbox, all sold on the market, store `1`. The
`enhancement_type` values above fit the items they were read from.

`family_inventory` is `2` on exactly the kinds of item the Family Inventory
guide ("What Items to Store") lists: food and elixirs (Balacs Lunchbox,
Ocean Draught), scrolls (Skill EXP +300% Scroll), pet feed (Organic Feed,
Cheap Feed), mount feed (Carrot, Dried Briar) and event coins and seals
([Event] Golden Troupe Coin, [Event] Drieghan Seal). Cooking ingredients such
as White Truffle Mushroom and Millennial Wild Ginseng store `0`. The tooltip
script shows a family bag mark when `checkPushFamilyInventory()` is true.

`season_item_type` decides which characters may use the item.
`PaGlobalFunc_Util_CheckSeasonEquip` in `global_util.luac` (decompiled with
unluac) compares `itemStaticWrapper:getSeasonItemType()` with four values:
`__eSeasonItemTypeUseAll` allows every character,
`__eSeasonItemTypeUseNormalCharacter` a character that is not a season
character, `__eSeasonItemTypeUseSeasonCharacter` a season character, and a
hardcore character may use only `__eSeasonItemTypeUseHardCoreCharacter`
items, which no other character may use. `global_util_ui_slot.luac` marks
the slot of a non-cash `UseSeasonCharacter` or `UseAll` item for a season
character. The Lua does not give the numbers. The English item descriptions
(LOC type 0, `str_id4` 1) place `1` and `0`: "Only equippable by Season
Characters." ends the description of 152 items and "Only Season Characters
may equip this gear." of 6 more, all `1`, while "Season Characters cannot
equip the obtained Blackstar weapon." and "Season Characters cannot equip the
Marni's Pocket Watch." stand on 12 items, all `0`. `2` and `3` are placed by
the items that hold them. Client 3473, base items:

| Value | Lua value | Base items | Examples |
| ----: | --------- | ---------: | -------- |
| 0 | `__eSeasonItemTypeUseNormalCharacter` | 47,888 | Kzarka weapons, food, quest items, node permits |
| 1 | `__eSeasonItemTypeUseSeasonCharacter` | 171 | `[Season]` Azwell, Militia and Elsh weapons, Kansha gear, Fughar's Memorandum and Riding Crop |
| 2 | `__eSeasonItemTypeUseAll` | 21,512 | Pearl Shop items (18,874), Tuvala gear, Basteer Longsword |
| 3 | `__eSeasonItemTypeUseHardCoreCharacter` | 879 | Crow gear (Sand Crow, Blood Crow), Pure Black Stone |

The name is the `SeasonItemType` column of the `Item_Table` sheet of the
version 1784 server datasheets (Class Array Field Matches); the decompiled
version 1784 server code reads the column as a number and stores it unchanged.
On client 1784 the Kzarka weapons and Combatant's Tuvala gear store `2`, on
client 3473 `0`; Tuvala gear stores `2` on both (Open Questions, Tuvala
Conversion Stones).

It is not the bind type bdo-data-extractor calls it. The bound text on the
tooltips comes from `vested_type` and `family_bound`, and "Cannot be
enhanced" shows on items with every value: in game (2026-10-05) Arsha's
Crossbow IV (`0`), Kansha Hexround (`1`), [Event] Urugon's Shoes (`2`) and
Young Crow Earring (`3`) all say it, and none of them has enchant levels.

`life_equip_type` and `life_restrict_type` are the two values the
equipment window reads before it asks the client for a Life Skill slot:
`panel_window_equipment_all_3` passes `getLifeEquipItemType()` and
`getLifeItemRestrictType()` to `ToClient_getEquipableSlotLifeEquipItem`,
and uses the current tab's life skill when the restrict type is
`__ePlayerLifeStatType_Count`. The Lua never gives the values; I matched
them to the 283 type 20 items on client 3464 by name. Restrict types `0`
to `9` are the Life Skill tabs in the order `panel_window_equipment_all_4`
lists them (`_lifeSlotPerType`): Collecting, Fishing, Hunting, Cooking,
Alchemy, Manufacture, Training, Trade, Harvest, Sail. Loggia Hunter's
Clothes store `2`, Cook's `3`, Alchemist's `4`, Trainer's `6`, Farmer's
Clothes `8`, and the Sethra's Artifacts run from Gathering EXP (`0`) to
Trading EXP (`7`), Farming EXP (`8`) and Sailing EXP (`9`); Barter EXP is
`9` too, since Sailing and Barter share a tab ("Sailing/Barter"). The same
numbers name the same life skills in `CppEnums.LifeExperienceType`. `15` is
"any" (`__ePlayerLifeStatType_Count`, which makes the window use the open
tab): accessories, Alchemy Stones of Life, knots, the orb, Margahan's
Artifact and the two all-life Sethra's Artifacts. The four Trader's Clothes
store `11`, which is not a tab.

| `life_equip_type` | Gear | Restrict type |
| ----------------- | ---- | ------------- |
| 0 to 5 | Lumbering Axe, Fluid Collector, Hoe (and Tweezers), Butcher Knife, Tanning Knife, Pickaxe | 0 |
| 6 | Artifacts (`__eLifeEquipItemType_Artifact`: two slots per life skill) | the artifact's life skill, or 15 |
| 7, 8, 10, 12, 14, 16, 18, 20, 21, 24 | Clothes of Gathering, Fishing, Hunting, Cooking, Alchemy, Processing, Training, Trading, Sailing, Farming | that life skill; `11` on Trader's Clothes |
| 9, 11, 13, 15, 17, 19, 22 | Fishing Chair, Hunting Bag, Ladle, Flask, Processing Stone, Riding Crop, Sailing Log | that life skill |
| 25, 26, 27, 28 | Necklace, Belt, Ring, Earring (the Lua names Ring and Earring, two slots each) | 15 |
| 29 | Alchemy Stone of Life, Life Spirit Stone | 15 |
| 30 to 35 | Knots: Bear Necessities (Hunting), Agris (Farming), Venecil (Processing), Canape (Cooking), Pavilla (Alchemy), Venia (Training) | 15 |
| 36 | Orb (Evergreen Orb, `__eLifeEquipSlotNo_JewelSlot`) | 15 |

No item stores `23`. The knots answer which gear takes them: each knot has
its own type, and the life skill in its description ("Activate the special
effect for Training", Venia Knot) is one of the six knot slots the Lua
defines (`__eLifeEquipSlotNo_*PearlAvatarJewelSlot`: Alchemy, Cooking,
Harvest, Hunting, Training, Manufacture).

The Life Skill tab's empty-slot tooltip (`panel_window_equipment_all_3`)
labels clothes slots `PANEL_TOOLTIP_EQUIP_UPPERBODY` (Armor) and the others
with `CppEnums.LifeEquipSlotString` (`global_define_cpp_enum`): Tool for the
life skill tools, the six gathering tool names, Artifact, Necklace, Belt,
Ring, Earring, Alchemy Stone, Knot and Orb. That table is keyed by
`__eLifeEquipSlotNo_*` values the Lua never sets, so the browser labels the
Slot column from `life_equip_type` instead, by the slot each type goes in.

The third string is the tooltip's Exchange Info. Mutant Enhancer stores
`<오염된 농장지> - 20개 교환: 마녀의 귀장식 1개`, twice more for Mark of Shadow
and Ogre Ring, and its tooltip in game (2026-10-05) shows the same in
English under "Exchange Info": `<Contaminated Farm>`, `Exchange 20: Witch's
Earring x1`, `Exchange 20: Mark of Shadow x1`, `Exchange 100: Ogre Ring x1`.
The English text is not in the item's LOC rows, so the client must build or
translate it from somewhere else.

## Icon Coverage

Measured against the 73,947 item IDs in `languagedata_en.loc` (`str_type=0`):

| Measure                                        | Value          |
| ---------------------------------------------- | -------------- |
| Items with a level-0 record                     | 69,292 (93.7%) |
| Sampled icon paths resolving to a real PAZ file | 99.3%          |
| Level-0 records carrying an icon path           | 100%           |

For comparison, deriving `product_icon_png/{item_id:08d}.png` from the ID alone
reaches only 14.9% of items, and indexing every ID-named icon under
`ui_texture/icon` by basename reaches 28.8%. The icon path stored here is the
only approach that covers items whose icon is named after a 3D asset
(furniture) or keyed by a cash-product ID rather than the item ID.

## Notes

- Two more files hold these blocks again, split at Message Tail `+0x2B`:
  [`itemenchantbackendtest.dbss`](itemenchantbackendtest_dbss.md) stores
  each block up to `life_restrict_type`, with no offset index, and
  [`itemenchantbackend.dbss`](itemenchantbackend_dbss.md) the rest, indexed
  by `itemenchantbackendoffset.dbss`. On client 3483 every block here is the
  two parts of its key put together, byte for byte.
- 17 `gamecommondata` tables store inline icon paths this way. After this file
  the largest are `cashproduct.dbss` (14,750 unique paths, keyed by cash product
  ID rather than item ID), `quest.dbss` (6,366) and `skilltype.dbss` (3,530).
- The icon path is why ~14,400 ID-named icons match no LOC item name: cash-shop
  items reference a product-ID icon such as
  `Icon/New_Icon/09_Cash/03_Product/00105099.dds` while the item itself is a
  different ID. Those icons are reachable only through a stored path.
- Reading the whole file to build an index costs a 194 MB decompress, which is
  too slow to repeat per launch; an index built from this file should be cached
  on disk and invalidated on the PAZ meta version, the way `paz/bdo_cache.py`
  already caches the entry list.
- Blocks are contiguous and the companion is sorted by key, so a targeted lookup
  can read a single block by offset without parsing the whole file.

## Field Names

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::ItemEnchantStaticStatus` holds `_itemType`, `_itemClassify`, `_gradeType`, the equip type (`_value`, `_isWeapon`, `_isSubWeapon`, `_isExtractable`, `_isUseAvatarMesh`, `_rangeType`, `_isTwoHanded`, `_equipSlotNo`, `_enchantFailType`), `_occupiedEquipNos` (31 slots then, 46 now), `_isDualWield`, `_itemMaterial`, `_dropAudioIndex`, `_weight`, `_isStackableXXX`, `_doApplyDirectly`, `_expirationPeriod`, `_vestedType`, `_isUserVested`, `_isDropableByDead`, `_isForJustTrade`, `_tradeType`, the usable class and servant flags, `_minLevel`, `_maxLevel`, `_lifeExperienceType`, `_lifeMinLevel`, the prices up to `_repairPrice`, the jewel fields, `_contentsEventType`, `_contentsEventParam1`, `_contentsEventParam2`, `_commerceType`, `_collectToolType`, `_collectTime`, `_checkItemActionNum`, `_dropRateByKill`, `_isNavigation`, `_needExplorePoint`, `_isAbandon`, `_hideFromNote`, `_isCash`, `_itemProductCategory`, `_isTerm`, `_isSellFromNpc`, `_guildStockLevel`, `_isDyeable`, `_isNotifyWorld`, `_targetType`, `_isTargetAlive`, the skill keys and further on `_objectKey`. The header stores the members it keeps in that order and leaves out the others, such as `_isDualWield`, `_dropAudioIndex`, the price levels and the jewel fields. The server-side `Item_Table` of the version 519 server emulator shares 31,057 base items with client 3464:

| Field | Offset | 2016 member | `Item_Table` column | Matching non-zero rows |
| ----- | ------ | ----------- | ------------------- | ---------------------: |
| item_material | `+0x3E` | `_itemMaterial` | `ItemMaterial` | 9,371 of 9,376 |
| do_apply_directly | `+0x44` | `_doApplyDirectly` | `DoApplyDirectly` | 7,235 of 7,240 |
| required_level | `+0x61` | `_minLevel` | `MinLevel` | 10,340 of 10,350 |
| max_level | `+0x65` | `_maxLevel` | `MaxLevel` | 4 of 4; server `0` is `0x7FFFFFFF` |
| life_exp_type | `+0x69` | `_lifeExperienceType` | `LifeExpType` | 183 of 183 |
| life_min_level | `+0x6A` | `_lifeMinLevel` | `LifeMinLevel` | 77 of 83 |
| repair_price | `+0x7E` | `_repairPrice` (i64) | `RepairPrice` | 3,700 of 3,714 |
| contents_event_type | `+0x86` | `_contentsEventType` | `ContentsEventType` | 4,833 of 4,888; server `0` is `171` |
| contents_event_param1 | `+0x88` | `_contentsEventParam1` | `ContentsEventParam1` | 3,988 of 4,058 |
| contents_event_param2 | `+0x90` | `_contentsEventParam2` | `ContentsEventParam2` | 289 of 340 |
| commerce_type | `+0xA0` | `_commerceType` | `CommerceType` | 1,146 of 2,702; every value the client sets agrees |
| item_action_number | `+0xA1` | `_checkItemActionNum` | `ItemActionNumber` | 753 of 759; server `0` is `65535` |
| hide_from_note | `+0xA3` | `_hideFromNote` | `HideFromNote` | 25,635 of 25,664 |
| is_cash | `+0xA4` | `_isCash` | `IsCash` | 9,268 of 9,808; the client sets 793 more |
| is_term | `+0xA6` | `_isTerm` | `IsTerm` | 3 of 3 |
| guild_stock_level | `+0xA7` | `_guildStockLevel` | `isGuildStockable` | 219 of 281 |
| is_target_alive | `+0xA9` | `_isTargetAlive` | `IsTargetAlive` | 31,051 of 31,051, and the 6 zeros |
| repair_endurance_count | `+0xAC` | - | `RepairEnduranceCount` | 3,043 of 3,043 |
| is_client_use | `+0xC7` | - | `IsClientUse` | 31 of 31 |
| node_free_trade | `+0xCA` | - | `NodeFreeTrade` | 206 of 206 |
| karma_type | icon end `+0x01` | - | `KarmaType` | 117 of 117 |
| is_removable | third string end `+0x11` | - | `IsRemovable` | 10,259 of 10,275 |
| cron_enchant_control | third string end `+0x16` | - | `CronEnchantcontrol` | 135 of 135 |
| is_notice_world_market | third string end `+0x18` | - | `isNoticeWorldMarket` | 4,670 of 4,688 |
| barter_type | third string end `+0x1B` | - | `BartarType` | 75 of 75 |
| is_dropable | third string end `+0x22` | - | `IsDropable` | 14,171 of 14,194 |
| is_exchange_item | third string end `+0x23` | `_isExchangeItem` | `IsExchangeItem` | 97 of 101 |
| is_navigation | third string end `+0x24` | `_isNavigation` | `IsNavigation` | 280 of 285 |
| item_access_level | third string end `+0x5A` | `_itemAccessLevel` | `ItemAccessLevel` | 15,971 of 16,591 |

The current client Lua reads several of these by name: `_minLevel`, `_maxLevel` and `isMaxLevelRestricted()` (tooltip use limit), `getLifeExperienceType()` and `getLifeMinLevel()`, `getCommerceType()`, `isHideFromNote()`, `getGuildStockLevel()`, `isItemTargetAlive()`, `_repairEnduranceCount`, `isNodeFreeTrade()` and `isApplyDirectly()`; the Block rows say where. The server sets `do_apply_directly` and `is_cash` on fewer items than the client (505 and 793 client-only rows), and `commerce_type` on more (1,556 rows the client stores as `0`); I read those as patches made after the server data. `karma_type`, `is_client_use`, `node_free_trade`, `repair_endurance_count` and the flags after the third string other than `is_exchange_item`, `is_navigation` and `item_access_level` are not in the 2016 struct, so their names rest on the server column.

The header fields named before also match their columns: `ItemType`, `GradeType`, `EquipType`, `Weight`, `IsStack`, `ExpirationPeriod`, `VestedType`, `IsUserVested`, `IsForTrade`, `TradeType`, `OriginalPrice`, `SellPriceToNpc`, `IsDyeable`, `Character_Key`, `EnduranceLimit`, `MarketCategory1` and `MarketCategory2`; the class columns `0` to `31` are the `class_mask` bits and `Pet_0` to `Pet_28` the `servant_kinds` bits. `marketable` (icon end `+0x00`) matches `isDisplayWorldMarket`.

The decompiled version 1784 server code reads `itemenchant.dbss` with its own
record reader, into the row its `Item_Table` loader fills, so each read shows
the column of its field. Fields Named From the 1784 Sheet has the fields named
that way.

### Fields Named From the 1784 Sheet

41 fields of the older layouts have their name from the `Item_Table` sheet of
the version 1784 server datasheets. I compared them with the 42,559 base items
that the official client 1784 file shares with the sheet. "Equal" counts the
items whose file value is the cell. The last column counts the shared items
whose file value is neither `0` nor `-1`, which are the ones that tell a field
apart from its neighbours.

| Field | Column | Read as | Cells set | Equal | Other than `0` and `-1` |
| ----- | ------ | ------- | --------: | ----: | ----------------------: |
| `sub_type` | `SubType` | u8 | 42,559 | 42,559 | 70 |
| `awaken_equip_type` | `AwakenEquipType` | u8 | 42,559 | 42,559 | 10 |
| `do_logging` | `doLogging` | u8 | 42,559 | 42,559 | 14,823 |
| `jewel_demolition_rate` | `JewelDemolitionRate` | i32 | 809 | 809 | 232 |
| `collect_tool_type` | `CollectToolType` | u8 | 169 | 169 | 169 |
| `collect_time` | `CollectTime` | i64 | 169 | 169 | 169 |
| `need_contribute` | `NeedContribute` | u16 | 183 | 183 | 183 |
| `is_abandon` | `IsAbandon` | u8 | 16 | 16 | 16 |
| `product_category` | `ProductCategory` | u8 | 42,559 | 42,559 | 13 |
| `is_notify_world` | `IsNotifyWorld` | u8 | 42,559 | 42,559 | 351 |
| `target_type` | `TargetType` | u8 | 42,559 | 42,559 | 25 |
| `enchant_difficulty` | `EnchantDifficulty` | u8 | 42,557 | 42,557 | 4,134 |
| `has_extraction_count` | `ExtractionCount` | u8 | 5,612 | 5,612 | 5,612 |
| `expiration_period_param1` | `ExpirationPeriod Param1` | i32 | 37 | 37 | 30 |
| `expiration_period_param2` | `ExpirationPeriod Param2` | i64 | 7 | 7 | 7 |
| `connect_ui` | `ConnectUi` | i32 | 1,599 | 1,599 | 1,549 |
| `market_filter_1` | `MarketFilter1` | u16 with `market_filter_2` | 5,802 | 5,802 | 5,802 |
| `market_filter_2` | `MarketFilter2` | u16 with `market_filter_1` | 100 | 100 | 100 |
| `item_properties` | `ItemProperties` | u32 | 25,035 | 25,035 | 139 |
| `is_dual_wield` | `IsDualWield` | u8 | 42,559 | 42,559 | 0 |
| `repair_time` | `RepairTime` | i64 | 7,806 | 7,806 | 6,477 |
| `maxest_percent_for_item_market` | `maxestPercentForItemMarket` | i32 | 42,559 | 37,658 | 11,467 |
| `minest_percent_for_item_market` | `minestPercentForItemMarket` | i32 | 42,559 | 35,315 | 11,467 |
| `base_price_for_item_market` | `basePriceForItemMarket` | i64 | 42,559 | 34,834 | 11,475 |
| `max_register_count_for_item_market` | `maxRegisterCountForItemMarket` | u16 | 42,559 | 41,349 | 10,031 |
| `jewel_equip_type` | `JewelEquipType` | u8 | 249 | 248 | 219 |
| `jewel_color_type` | `JewelColorType` | u8 | 249 | 249 | 221 |
| `jewel_varied_level` | `JewelVariedLevel` | i32 | 0 | 0 | 0 |
| `drop_rate_by_kill` | `DropRateByKill` | i32 | 42,559 | 42,559 | 0 |
| `expiration_period_type` | `ExpirationPeriod Type` | u8 | 37 | 37 | 7 |
| `cron_key` | `CronKey` | u16 | 2,186 | 2,186 | 2,186 |
| `drop_mesh_key` | `DropMeshKey` | u32 | 1 | 1 | 1 |
| `fairy_feed_key` | `FairyFeedKey` | u16 | 2,395 | 2,395 | 2,395 |
| `contents_event_param3` | `ContentsEventParam3` | i32 | 24 | 24 | 13 |
| `servant_supply_type` | `ServantSupplyType` | u8 | 207 | 207 | 203 |
| `servant_supply_value` | `ServantSupplyValue` | u32 | 207 | 207 | 207 |
| `sell_at_once` | `SellAtOnce` | u8 | 384 | 384 | 384 |
| `restore_type` | `RestoreType` | u8 | 42,559 | 42,559 | 4,459 |
| `impossible_copy` | `ImpossibleCopy` | u8 | 28 | 28 | 28 |
| `olympic_item_type` | `OlympicItemType` | u8 | 42,559 | 42,559 | 33,180 |
| `special_weapon_hit_effect` | `SpecialWeaponHitEffect` | u32 | 120 | 120 | 97 |

"Read as" is the type the decompiled version 1784 server code reads. It fills the
same row field from the client file and from the sheet, which ties the field to
the column a second way:

```text
from itemenchant.dbss:  row.enchant_difficulty = next u8 of the block
from Item_Table:        row.enchant_difficulty = cell "EnchantDifficulty"
```

- `has_extraction_count`: `ExtractionCount` and `CronCount` hold the same `0` or `1`, so
  the values fit both. The server code reads the field into the `ExtractionCount`
  row field.
- `item_properties` is a u32 in the older layouts and one byte from Layout 55 on.
- `expiration_period_param2`, `awaken_equip_type`, `product_category` and
  `is_abandon` rest on 7 to 16 items with a value, so the read order counts for
  more than the values there.
- `market_filter_1` and `market_filter_2` are read together as one u16. The sheet
  loader fills the first byte of that row field from `MarketFilter1` and the
  second from `MarketFilter2`.
- `is_dual_wield`, `drop_rate_by_kill` and `jewel_varied_level` are `0` on every
  item, and `drop_mesh_key` is set on item 720904 only. Their names rest on the
  server code.
- The four item market fields differ from the sheet on 1,210 to 7,725 items.
  Their names rest on the server code too, and the newer layouts have the same
  four in the same order.
- `jewel_equip_type` is `11` on item 15653, where the sheet has `5`.
- `repair_time` is the sheet value with its fraction cut off.

`max_register_count_for_world_market` is read into the row field of
`maxRegisterCountForWorldMarket`, where the loader stores `0` as
`0x7FFFFFFFFFFFFFFF`. With that rule 40,550 of the 42,559 items match. In game it
was neither the listing limit nor the pre-order limit (Message Tail `+0x00` in
Layout 58).

`avatar_type` is `0` on the 64 shared items with `AvatarType` `1` and `1` on all
others. The server code turns the column around the same way when it loads the
sheet.

These fields hold a value the server code works out from its column. I repeated
the rule on the same 42,559 items:

| Field | Column | Rule | Items that follow it | Items set |
| ----- | ------ | ---- | -------------------: | --------: |
| `occupied_equip_types` | `OccupiedEquipNo` | The numbers of the cell, then the equip type count | 42,559 | 2,643 |
| `item_wear_skill_type`, `item_wear_skill_value` | `ItemWearSkill` | The two numbers of the cell (`2,100`), `9` and `0` when it is empty | 42,559 | 498 |
| `attack_type` | `AttackType` | One bit per number, bit `n` for `n` | 42,559 | all, `1` |
| `contents_group_keys` | `ContentsGroupKey` | One hash per number in the cell | 42,556 | all |
| `character_entries` | `ExchangePosition` | The pairs of the cell, a character and a dialog index | 42,557 | 879 |
| `limit_damage_siege_object` | `LimitDamageSiegeObject` | The cell | 42,559 | 0 |
| `destroy_probability` | `DestroyProbability` | The cell | 42,559 | 0 |
| `popup_result_buffs` | `PopupResultBuff` | One u16 per buff in the cell | 42,559 | 0 |

The 512 numbers in `ContentsGroupKey` go to 512 hashes, one each. The last three
rest on the server code, since no item sets them. `extended_slots` holds the
equipment slot of each type in `occupied_equip_types`.

### Fields Named From the Newer Sheet

The server datasheets of about client 2052 have two `Item_Table` columns the
version 1784 ones lack. Both equal the fields of client 2052 on all 47,307 base
items the two share:

- `sellCountForWorldMarket` is `sell_count_for_world_market`, set on 10,423.
- `addBuyCountForWorldMarket` is the pair `add_buy_counts_for_world_market`, set
  on 1,082. What sets the two numbers apart is open: they are equal on client
  2052, and the second is half of the first on most items of client 3561.

`is_force_display_world_market` is `1` on 341 of the 347 items client 3561 shares
with that sheet and `isForceDisplayWorldMarket` sets. `is_notice_world_market`,
the byte before it, holds 6,383 of 6,396 in the same comparison, so I read the
six as later changes. The game code of client 1784 has a getter of the name.

### Message Tail Flags

Client 3412 moved flags from other parts into the Message Tail. Each byte below
is equal on the 68,796 base items clients 3402 and 3412 share, except
`is_disposal_warehouse`, which differs on 10:

| Layout 55 on | Layout 54 |
| ------------ | --------- |
| `has_extraction_count` | Window Part `has_extraction_count` |
| `is_unbreakable` | End Part `is_unbreakable` |
| `sell_at_once` | End Part `sell_at_once` |
| `impossible_copy` | End Part `impossible_copy` |
| `unknown_1e` | End Part `unknown_equip_group_keys_0b` |
| `unknown_1f` | End Part `unknown_after_equip_group_keys`, first byte |
| `is_disposal_warehouse` | Window Part `is_disposal_warehouse` |
| `is_abandon` | Popup Part `is_abandon` |
| `is_notify_world` | Popup Part `is_notify_world` |

### Flags Without a Name

- `unknown_1f` is `1` on 81 base items of client 3561, and all 81 have `[PC방]`
  (PC room) in their Korean name. Another 286 items with that text store `0`. The
  game code of client 1784 has a getter `isPcRoomOnly`, but that client does not
  store the byte in this file, so nothing ties the two.
- `unknown_1e` is `1` on 11,448 base items, 10,395 of them `item_type` 10 (boxes).
- The second byte of `unknown_12` is `1` on 22,030 base items. Clients up to 2250
  store one byte there, not two.

### Fields Named From the 2016 Struct and the Game Code

No sheet column holds these fields. The first group has a Lua getter: the
decompiled version 1784 game code reads each one into a row field, and the getter
returns that row field. Most also sit at the place of a 2016 member:

| Field | Lua getter | 2016 member | Check |
| ----- | ---------- | ----------- | ----- |
| `is_enchantable` | `isEnchantable` | - | Agrees with "has a block above level 0" on 71,898 of 71,900 base items (client 3561) |
| `mental_card_key` | `getMentalCardKey` | `_mentalCardKeyForBuff` | 5,986 of 6,042 keys are in `mentalcard.dbss` (client 3561) |
| `extraction_count` | `getExtractionCount_s64` | `_extractionCount` | |
| `cron_count` | `getCronCount_s64` | - | Three times `extraction_count` on every base item |
| `cash_product_keys` | `getCashProductNoAt` | - | All 117,899 entries are in `cashproduct.dbss` (client 3561) |
| `set_option_key` | `_setOptionKey` | `_setOptionKey` | All 519 keys are in `setoption.dbss` (client 3561) |
| `dialog_index` | `getDialogIndexByIdx` | `CharacterIndexKey` | See `character_entries` above |
| `trade_price_type` | `getTradePriceType` | - | The sheet's `PriceType`, `Silver` for `0` and `Shell` for `6` |
| `price_type` | `isPrice` | - | Set on the currencies only |
| `is_unbreakable` | `isUnbreakable` | - | `1` exactly where `max_durability` is `32,767` (client 1784) |
| `is_disposal_warehouse` | `isDisposalWareHouse` | `_isDisposalWareHouse` | The sheet's `IsDisposalWareHouse` differs on 9,211 items |
| `random_option_type` | `isRandomOptionTarget` | - | `3` in every block: neither a target (`0`, `2`) nor a material (`1`, `2`) |
| `is_change_equip_item` | `_isChangeEquipItem` | - | Always `0` |

The second group has no getter I know of. The names are the 2016 members at the
same place in the read order of client 1784. The game code there reads the width
of the member, and the named fields next to it are the 2016 members next to it:

| Field | 2016 member | Field before | Field after | Values |
| ----- | ----------- | ------------ | ----------- | ------ |
| `max_price`, `min_price`, `maxest_price`, `minest_price` | `_maxPrice`, `_minPrice`, `_maxestPrice`, `_minestPrice` | `repair_time` (`_repairTime`) | `maxest_percent_for_item_market` (`_maxestPricePercent`) | Follow from the base price, see Market Prices |
| `is_sell_from_npc` | `_isSellFromNpc` | `is_term` (`_isTerm`) | `guild_stock_level` (`_guildStockLevel`) | All 2,502 items are in a shop list (client 3561) |
| `can_buy_from_trade_npc` | `_canBuyFromTradeNpc` | `trade_type` (`_tradeType`) | `class_mask` (`_usableClassType`) | Always `0` |
| `quest_no` | `_questNo` | `character_id` (`_objectKey`) | `destroy_probability` (`_destroyRate`) | Always `0` |
| `is_remove_hide_exchange_npc` | `_isRemoveHideEnchangeNPC` | `character_entries` (`_exchangeItemNPCInfoList`) | `set_option_key` (`_setOptionKey`) | Always `0` |
| `is_alchemy_key_item`, `alchemy_material_no`, `alchemy_material_quality`, `is_manufacture_item` | `_isAlchemyKeyItem`, `_alchemyMaterialNo`, `_alchemyMaterialQuality`, `_isManufactureItem` | `set_option_key` (`_setOptionKey`) | `mental_card_key` (`_mentalCardKeyForBuff`) | Always `0` |

The struct has more members between some of these, and none of them is a byte the
file is missing. They are pointers to rows of other tables, lists of such pointers,
and after `_questNo` the condition text, which the file stores among its texts as
`use_condition`, with its parsed form. The four alchemy fields are one run:
the widths u8, u16, u16 and u8 fill the space between the two keys exactly. Values
cannot confirm the names of the fields that are always `0`.

Three single bytes follow `mental_card_key` on client 1784, `unknown_old_162`.
The 2016 members there are `_isDontDrop`, `_isDontUse` and `_isCantBuy`, but the
next field, `enchant_difficulty`, has no 2016 member, so only one side lines up
and I left them without names.

Later layouts up to 54 place some of these fields elsewhere. `mental_card_key` moved
to Item Limits, which leaves nine zero bytes between `set_option_key` and
`enchant_difficulty`: the alchemy run and the three bytes, `unknown_09` there.
`can_buy_from_trade_npc` sits after `is_dropable`, still in the client 1784 order
once the fields that moved away are left out. Layouts 55 to 58 have seven bytes in
place of the nine. I cannot tell which two are gone, so Window Part `unknown_02` has
no name.

`random_option_type` was named `enchant_fail_type` here before. That is another
field, in Item Front.

`item_improvement_keys`, `equip_group_keys` and `cron_key` rest on the tables they
point to. `cron_key` is what `getCronKey()` returns.

### Market Prices

The four prices follow from three other fields on 14,142 of the 15,649 base items
of client 3561 with a base price, within 0.2%:

```text
max_price    = base_price_for_item_market × 1.05
min_price    = base_price_for_item_market × 0.95
maxest_price = base_price_for_item_market × (1 + maxest_percent_for_item_market / 1,000,000)
minest_price = base_price_for_item_market × (1 - minest_percent_for_item_market / 1,000,000)
```

The four miss together on the other 1,507. On all 15,649 the order is
`minest_price`, `min_price`, `max_price`, `maxest_price`, lowest first.

## Open Questions

### Enchant Data Fields

Only the fields named in Block and After the Icon are checked
here. The fields below have a name there that neither bdocodex
nor my own items could confirm (2026-10-05):

- **Trade type `4`**: Redfin Anthias, Opah and 107 other fish. bdocodex says
  they sell to Trade Managers, like the `0` fish (Cano Toadfish); what sets
  them apart is open. The Trade column shows both as Trade Manager.
- **`max_register_count_for_world_market`** (market registration limit there): in
  game it is neither the listing nor the pre-order limit.
- Icon Tail `unknown_0e` is `2` on 80 base items and `0` on the others (client
  3561), 64 of them `item_type` 0 such as Dawn Black Stone, and matches no
  `Item_Table` column.
- **Dye parts**: `+0xAC` is not the count (it is `repair_endurance_count`),
  and no byte of the block holds it; where the client gets it (likely the
  model) is open.

### Header Fields Without a Meaning

These fields have a known shape on client 3464 but no confirmed meaning:

- What `sub_types` stands for is open. The bytes are on mount and ship gear
  only, and equal the `Item_Table` column `SubType` on all 70 items that clients
  1784 and 3561 share and set. The Epheria Carrack and Oquilla parts store `1`
  to `4` in the order Advance, Balance, Volante, Valor. It is not the servant
  kind, which is `servant_kinds`, so the bytes may pick a model or tier within
  one kind.
- Message Tail `unknown_08` sorts the items into 19 groups (client 3561), such as
  `3` equipment, `5` crystals, `10` furniture, `12` outfit helmets, `13` boxes,
  `14` outfit armor, `15` outfit shoes, `16` outfit gloves and `18` underwear. It
  first appears on client 2218. What reads it is open.
- `unknown_after_equip_group_keys` holds one number: `3` on 30,549 base items,
  `100` on 9,939, `1` on 1,172, `50` on 931 and `0` on the others (client 3561).
  Client 2052 stores `10`, `500`, `1` and `200` there. The `50` and `100` are on
  equipment only.
- `item_type` 12 to 19 have no name in the client Lua.
- `life_equip_type` `23` is stored by no item; by its place between
  Sailing (21, 22) and Farming (24) it may be Barter gear.
- `life_restrict_type` `11` on the four Trader's Clothes is not a Life Skill
  tab; how the window places them in the Trade tab's clothes slot is open.

### Tuvala Conversion Stones

The 11 `[Season] Tuvala ... Conversion Stone` items (8043 to 8053,
`season_item_type` `0`) say one stone turns Tuvala gear into gear "that can
be equipped by non-Season Characters", but Tuvala gear stores `2`
(`UseAll`) on clients 1784 and 3473. What the conversion changes is open.

### Items Without a Record

4,655 of the 73,947 LOC item IDs have no level-0 record. Whether these are
unreleased, region-specific, or simply not enchantable is unknown, and it is
also unconfirmed whether they have an icon reachable some other way.

### Second Block String

The optional second string, `acquire_action` (`second_string` in the parser),
looks like an effect or sound tag (`ITEM_BIC_HIT_1` through `ITEM_BIC_HIT_4`
were observed) and appeared in 46 of 350 sampled blocks, all of them weapons or
armour. What consumes it, and whether other tag families exist, is unconfirmed.
Earlier versions called it `effect_tag` and showed it as an Effect Tag column;
it stays on the record for search and CSV but is no longer shown.

### Contents Event Types Past the Enum

Items store `contents_event_type` values above `86`, up to `170` (`114` on 386
base items and `149` on 218, client 3474), past the end of the Lua
`CppEnums.ContentsEventType` at `86`. Which events they are, and what
`contents_event_param1` and `param2` hold for the types other than `59` and
`98` (see Contents Event), is not worked out here; the Use Event column
shows the bare number and the Event Param columns the stored values.
