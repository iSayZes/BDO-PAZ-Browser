# `panel_window_journal_page_all.luac`

## Purpose

The story page that opens from the detail button of a book.
The bytes follow [`luascript_luac.md`](luascript_luac.md).

## Calls Into Client Data

| Call                                                                                             | What the script does with it | Format doc field                                                                                                                                                | Client |
| ------------------------------------------------------------------------------------------------ | ---------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| `bookSS:getScenarioDesc()`                                                                       | Text of the page             | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `scenario_desc_ref`                                                                  | 3561 |
| `textureInfo:getPageBaseTextureID()`                                                             | Background of the page       | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `page_base_texture_ref`                                                              | 3561 |
| `textureInfo:getPageBtnBaseTextureID()`, `getPageBtnOnTextureID()`, `getPageBtnClickTextureID()` | Button of the page           | [`journalinfostaticstatusv2.bss`](../bss/journalinfostaticstatusv2_bss.md) `page_btn_base_texture_ref`, `page_btn_on_texture_ref`, `page_btn_click_texture_ref` | 3561 |

## Versions

Client 3412 ships a script of this name, and `journalinfostaticstatusv2.bss`
first ships on client 3537. The calls above are those of client 3561.
