# `panel_window_expiriencewiki_all_2.luac`

## Purpose

Opening, closing and linking of the in-game wiki window, a web view. Its
`source` is `window\expiriencewiki\panel_window_expiriencewiki_all_2.lua`. The
bytes follow [`luascript_luac.md`](luascript_luac.md). On client 3561 the script
is 7,991 bytes.

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `PaGlobalFunc_ExpirienceWiki_WebDetailDescLinkOpen(keyword, hashID)` | Opens the web address of `__eWebUrl_InGameCashWebDescUrl` with `keyword` at its end, and sets `hashID` as the hash of the page. Called by the Web button of [`panel_ingamecashshop.luac`](panel_ingamecashshop_luac.md) | [`cashproduct.dbss`](../dbss/cashproduct_dbss.md) `web_keyword`, `web_hash_id` | 3561 |

## Versions

Client 3002 has `PaGlobalFunc_ExpirienceWiki_WebDetailDescLinkOpen` and client
2995 does not.
