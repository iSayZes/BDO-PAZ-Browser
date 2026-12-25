# `panel_window_journal_book_all.luac`

## Purpose

The open book of the adventure journal: the pages, the left and right buttons
and the page effects.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call                                                                                                | What the script does with it           | Format doc field                                                                                                                                                      | Client |
| --------------------------------------------------------------------------------------------------- | -------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| `journalSS:getJournalKey()`, `bookSS:getJournalBookKey()`                                           | Keys the bookmark is saved under       | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `journal_key`, `book_key`                                                                  | 3561 |
| `textureInfo:getBookBaseTextureID()`                                                                | Background of the book                 | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `book_base_texture_ref`                                                                    | 3561 |
| `textureInfo:getBookBtnLBaseTextureID()`, `getBookBtnLOnTextureID()`, `getBookBtnLClickTextureID()` | Left page button                       | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `book_btn_l_base_texture_ref`, `book_btn_l_on_texture_ref`, `book_btn_l_click_texture_ref` | 3561 |
| `textureInfo:getBookBtnRBaseTextureID()`, `getBookBtnROnTextureID()`, `getBookBtnRClickTextureID()` | Right page button                      | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `book_btn_r_base_texture_ref`, `book_btn_r_on_texture_ref`, `book_btn_r_click_texture_ref` | 3561 |
| `textureInfo:getBookHiddenBaseTextureID()`                                                          | Picture of a page that is still hidden | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `book_hidden_base_texture_ref`                                                             | 3561 |
| `textureInfo:getBookLeftPageEffect()`, `getBookRightPageEffect()`                                   | Effects of turning a page              | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `book_left_page_effect_ref`, `book_right_page_effect_ref`                                  | 3561 |
| `ToClient_getBookPageConditionIndex(journal, book)`                                                 | The page set that applies              | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `page_sets`                                                                                | 3561 |
| `ToClient_getBookPageCount(journal, book, set)`                                                     | Number of pages                        | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `page_count`                                                                               | 3561 |
| `ToClient_getBookPageQuestNo(journal, book, set, page)`                                             | The quest a page tells about           | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `pages`                                                                                    | 3561 |

## Versions

Client 3412 ships a script of this name, and `journalinfostaticstatusv2.bss`
first ships on client 3537. The calls above are those of client 3561.
