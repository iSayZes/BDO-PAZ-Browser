# `panel_window_season_equipment_upgrade_all_1.luac`

## Purpose

The season equipment window (`Panel_Window_Season_Equiptment_Upgrade_All`):
a Naru item goes into the left slot, the window shows the Tuvala item it
turns into, and its button starts the conversion. Its `source` is
`window\equipment\panel_window_season_equipment_upgrade_all_1.lua`. The
bytes follow [`luascript_luac.md`](luascript_luac.md). On client 1784 the
script is 10,538 bytes. Its partner
`panel_window_season_equipment_upgrade_all_2.luac` takes an item only when
its item static status has `_isChangeEquipItem` set and sends the
conversion with `ToClient_RequestChangeEquipItem(inventoryType, slotNo)`.

## Calls Into Client Data

| Call                                                         | What the script does with it                                                                 | Format doc field                                                                   | Client |
| ------------------------------------------------------------ | -------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | ------ |
| `ToClient_getTubalaItemForNaruItemEnchantKey(itemEnchantKey)` | The Tuvala item of the Naru item in the slot, passed to `getItemEnchantStaticStatus` for the result slot's icon and tooltip | [`equipitemchanage.bss`](../bss/equipitemchanage_bss.md) `key`, `to_item_key` | 1784   |

## Versions

Client 1754 ships the script first, the same client where `equipitemchanage.bss`
first ships. The script of client 3537 still calls
`ToClient_getTubalaItemForNaruItemEnchantKey`, while that client's
`equipitemchanage.bss` holds no rows.
