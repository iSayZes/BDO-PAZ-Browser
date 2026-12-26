# `panel_widget_menu_remake_3.luac`

## Purpose

The data part of the main menu (Esc menu): it builds the list of categories
and their entries, with what each entry opens and whether it is available,
and takes titles, icons and badges from the client. Its `source` is
`widget\menu\panel_widget_menu_remake_3.lua`. The bytes follow
[`luascript_luac.md`](luascript_luac.md). On client 3561 the script is
44,808 bytes.

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `ToClient_RequestEscMenuSize()`, `ToClient_RequestEscMenuFromIndex(i)` | Walks the categories | [`menu.bss`](../bss/menu_bss.md) rows | 3561 |
| `ToClient_RequestEscSubMenuFromIndex(i, j)` | Entry `j` of category `i` | [`submenu.bss`](../bss/submenu_bss.md) Menu Entry | 3561 |
| `getUrl()`, `_ddsGridx1` to `_ddsGridy2` of an entry | Icon of the entry | [`submenu.bss`](../bss/submenu_bss.md) `icon_ref`, `icon_x1` to `icon_y2` | 3561 |
| `getTagType()` of an entry | Picks the New, Hot, Event or Update badge | [`submenu.bss`](../bss/submenu_bss.md) `tag` | 3561 |
| `ToClient_RequestEscSubMenuIsShowTagFromIndex(i, j)` | Draws the badge only when it returns true | [`submenu.bss`](../bss/submenu_bss.md) `tag`, `date` | 3561 |

## Enums Used

The script compares `getTagType()` with the globals `__eSubMenuTagType_New`,
`_Hot`, `_Event` and `_Update`, and sets `__eSubMenuTagType_None` on an entry
the client does not return. On the Russian service entries `123` and `124`
never show the New badge.

## Versions

Client 1462 ships the script without the badge calls. Client 1466, the first
one with `submenu.bss`, has them.
