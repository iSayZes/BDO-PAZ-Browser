# `panel_window_journal_main_all_1.luac`

## Purpose

The adventure journal window (`Panel_Window_Journal_Main_All`): the main story
picker, the bookshelf with the books of a journal and the progress bar of each book.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call                                                           | What the script does with it                                                                     | Format doc field                                                                                                                                                                           | Client |
| -------------------------------------------------------------- | ------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ------ |
| `ToClient_getJournalInfoStaticStatusV2(index)`                 | One journal. The script sorts the journals into the main and side list by `getJournalCategory()` | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `category`                                                                                                      | 3561 |
| `journalSS:getBookListCount()`, `getBookInfoStaticStatus(i)`   | The books on the shelf                                                                           | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `book_count`, `books`                                                                                           | 3561 |
| `textureInfo:getTitleString()`                                 | Text of the main story buttons                                                                   | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `title_ref`                                                                                                     | 3561 |
| `journalSS:getMainStorySelectTextureId(type)`                  | The three textures of a main story button                                                        | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `main_story_select_base_texture_ref`, `main_story_select_on_texture_ref`, `main_story_select_click_texture_ref` | 3561 |
| `bookSS:getTitleString()`                                      | Name of a book that can be opened                                                                | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `book_title_ref`                                                                                                | 3561 |
| `bookSS:getJournalBookType()`                                  | A story book opens the book window, a reward book the achievement window                         | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `book_type`                                                                                                     | 3561 |
| `bookSS:getFirstQuestNo()`                                     | The book counts as started once this quest is accepted or cleared                                | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `quests`                                                                                                        | 3561 |
| `bookSS:getTotalQuestCount()`                                  | Divides `ToClient_getJournalInfoClearQuestCountV2(journal, book)` for the progress bar           | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `total_quest_count`                                                                                             | 3561 |
| `bookSS:getDetailButtonTextureId(type)`                        | The textures of the detail button                                                                | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `detail_btn_texture_refs`                                                                                       | 3561 |
| `bookSS:getDetailViewString()`                                 | Text of the detail button, with a string sheet text when it is empty                             | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `unknown_str_ref`?                                                                                              | 3561 |
| `ToClient_getJournalBookCoverTextureIdV2(journal, book, type)` | The cover of a book, normal and mouse-over                                                       | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `covers`, `texture_normal_ref`, `texture_over_ref`                                                              | 3561 |

## Enums Used

`__eJournalCategory_Main` and `__eJournalCategory_Side`,
`__eJournalBookType_Story` and `__eJournalBookType_Reward`, and
`__eUITextureTypeBase`, `__eUITextureTypeOn` and `__eUITextureTypeClick`.

## Versions

Client 3412 ships a script of this name, and `journalinfostaticstatusv2.bss`
first ships on client 3537. The calls above are those of client 3561.
