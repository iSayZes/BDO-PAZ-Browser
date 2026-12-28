# `panel_event_specialpass_all_1.luac`

## Purpose

The Special Pass window of the event menu: one tab per pass type, the
running pass of that type with its title, period and description, and the
reward slots of its steps with the free and the pass item and the Pass
Points of each step. Its `source` is
`window\event\panel_event_specialpass_all_1.lua`. The bytes follow
[`luascript_luac.md`](luascript_luac.md); on client 3537 the script is
41,920 bytes.

## Calls Into Client Data

| Call                                                        | What the script does with it                                                     | Format doc field                                                                  | Client |
| ----------------------------------------------------------- | -------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | ------ |
| `ToClient_GetCurrentSpecialPassKey(passType)`               | The running pass of a type tab                                                   | [`specialpass.bss`](../bss/specialpass_bss.md) `pass_key`, `content_type`         | 3537   |
| `ToClient_GetSpecialPassTitle(passKey)`                     | Title of the window                                                              | [`specialpass.bss`](../bss/specialpass_bss.md) `title_index`                      | 3537   |
| `ToClient_GetSpecialPassPeriod(passKey)`                    | Date line under the title                                                        | [`specialpass.bss`](../bss/specialpass_bss.md) `period_index`                     | 3537   |
| `ToClient_GetSpecialPassDesc(passKey)`                      | Description text                                                                 | [`specialpass.bss`](../bss/specialpass_bss.md) `description_index`                | 3537   |
| `ToClient_GetSpecialPassItemEnchantKey(passKey, isPass, i)` | Item of step `i`: the free item with `isPass` false, the pass item with true     | [`specialpass.bss`](../bss/specialpass_bss.md) `basic_item_key`, `pass_item_key`  | 3537   |
| `ToClient_GetSpecialPassItemCount(passKey, isPass, i)`      | Count shown on the slot                                                          | [`specialpass.bss`](../bss/specialpass_bss.md) `basic_item_count`, `pass_item_count` | 3537 |
| `ToClient_GetSpecialPassItemRewardPoint(passKey, i)`        | Pass Points that unlock step `i`                                                 | [`specialpass.bss`](../bss/specialpass_bss.md) `reward_point`                     | 3537   |
| `ToClient_GetSpecialPassTextureID(passKey, textureType)`    | Textures of the window background, title image, title line, Pearl Shop button (normal, hover, click) and item slots | [`specialpass.bss`](../bss/specialpass_bss.md) `texture_indices` | 3537   |

## Enums Used

The script compares globals, not `CppEnums`: `__eSpecialPassContentType_Daily`,
`_Solare`, `_Monster`, `_Barter` and `_Collect` pick the type tab and the
Pass Points text (`content_type`); `__eSpecialPassTextureIDType_MainBg`,
`_Title`, `_DecoLine`, `_PearlShopButton`, `_PearlShopButton_On`,
`_PearlShopButton_Click`, `_ItemSlotNormal` and `_ItemSlotNoticeLine` pick
one of the eight `texture_indices`.

## Versions

Client 2052 ships the script first, and `specialpass.bss` first appears in it
too. Client 3537 adds `ToClient_GetSpecialPassTextureID`, the same client where `specialpass.bss`
gains `texture_indices` (its Layout 3); the script of client 3482 reads the other calls of the
table.
