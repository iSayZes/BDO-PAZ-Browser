# `panel_window_artifacts_exchange_all_1.luac`

## Purpose

The window that exchanges lightstones for a new one and purifies imperfect
lightstones. Its `source` is
`window\artifacts\panel_window_artifacts_exchange_all_1.lua`. The bytes follow
[`luascript_luac.md`](luascript_luac.md). On client 3561 the script is
52,276 bytes.

## Calls Into Client Data

| Call | What the script does with it | Format doc field | Client |
| ---- | ---------------------------- | ---------------- | ------ |
| `getArtifactItemStaticStatusWrapper(true, 0, 0)` | Shows the item in the reward slot of the exchange | [`gameoption.bss`](../bss/gameoption_bss.md) `exchange_light_stone_item_key` | 3561 |
| `getArtifactItemStaticStatusWrapper(false, type, 0)` | Collects the item keys that can be purified, for types `0` to `3` | [`gameoption.bss`](../bss/gameoption_bss.md) `purify_light_stone_item_keys`, first of each pair | 3561 |
| `getArtifactItemStaticStatusWrapper(false, type, 1)` | Shows the item in the reward slot of the purification | [`gameoption.bss`](../bss/gameoption_bss.md) `purify_light_stone_item_keys`, second of each pair | 3561 |
| `ToClient_GetLightStonePurifyPrice()` | The price of a purification | Not found in `gameoption.bss` | 3561 |

The background of a type is `stc_PurifyFireBG` for `0`, `stc_PurifyEarthBG` for
`1`, `stc_PurifyWindBG` for `2` and `stc_PurifyGrassBG` for `3`, the order of the
pairs in the file.

## Versions

Of the clients I read, 2052 is the first with the script. It is also on clients
2059, 2067, 2073, 3302 and 3561.
