# `panel_window_familyworkregist_all_1.luac`

## Purpose

The window that sends a character of the family to work
(`Panel_Window_FamilyWorkRegist_All`): a category, a work, a place and a count.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call                                                                                                          | What the script does with it                                                          | Format doc field                                                                              | Client |
| ------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------- | ------ |
| `ToClient_GetFamilyWorkCategoryMaxCount()`, `ToClient_GetFamilyWorkCategorypString(category)`                 | The category list                                                                     | [`familyworkoption.bss`](../bss/familyworkoption_bss.md) `category_count`, `category_name_kr` | 3561 |
| `ToClient_GetFamilyWorkTypeInCategory(category, i)`                                                           | The works of a category                                                               | [`familyworkoption.bss`](../bss/familyworkoption_bss.md) `work_types`                         | 3561 |
| `ToClient_GetFamilyWorkTypeGroupString(workType)`                                                             | Name of a work                                                                        | [`familyworkoption.bss`](../bss/familyworkoption_bss.md) `work_type_name_kr`                  | 3561 |
| `ToClient_GetFamilyWorkWhereDataCount(workType)`, `ToClient_GetFamilyWorkWhereGroupIndexByIndex(workType, i)` | The places of a work                                                                  | [`familyworkoption.bss`](../bss/familyworkoption_bss.md) `place_count`, `place_index`         | 3561 |
| `ToClient_GetFamilyWorkWhereGroupString(workType, place)`                                                     | Name of a place                                                                       | [`familyworkoption.bss`](../bss/familyworkoption_bss.md) `place_name_kr`                      | 3561 |
| `ToClient_GetFamilyWorkWhereGroupMentalCardExist(workType, place)`                                            | Greys out the place while it returns false and shows `eErrNoFamilyWorkNeedMentalCard` | [`familyworkoption.bss`](../bss/familyworkoption_bss.md) `knowledge_id`                       | 3561 |

## Enums Used

`__eFamilyWorkType_Fishing` picks the fish grade buttons.

## Versions

Client 3537 ships the script first, with the first `familyworkoption.bss`.
