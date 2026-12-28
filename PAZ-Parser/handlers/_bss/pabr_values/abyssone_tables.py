"""Layouts of the Magnus (`AbyssOne`) tables that fit the PABR value tables.

The four files have no PABR magic: a u32 count, then the rows.
`abyssoneaudioinfo.bss` is not one of them.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from _common.instance_field import instance_field_name
from _common.knowledge import knowledge_name
from _common.town import town_name
from .abyssone_names import equip_slot_text, move_text, preset_text
from .layout import Framing, NameLookup, RowCount, ValueField, ValueTable


_COIN_MAP_KEY = ValueField(
    "map_key", "H", "mapKey", NameLookup("instance_field_name", "instanceField", instance_field_name)
)
_COIN = ValueTable(
    "abyssonecoin.bss",
    (_COIN_MAP_KEY, ValueField("open_need_coin", "Q", "openNeedCoin")),
    RowCount.COUNTED,
    Framing.BARE,
    clients=(ClientRange(2011),),
    older_layouts=(
        # Layout 1. The handler shows the columns of the newest layout, so these two get none.
        ValueTable(
            "abyssonecoin.bss",
            (_COIN_MAP_KEY, ValueField("first_clear_coin", "Q"), ValueField("add_clear_coin", "Q")),
            RowCount.COUNTED,
            Framing.BARE,
            clients=(ClientRange(2005, 2005),),
        ),
    ),
)

_WAREHOUSE = ValueTable(
    "abyssonewarehouse.bss",
    (
        ValueField("region_key", "H", "regionKey", NameLookup("region_name", "region", town_name)),
        ValueField("knowledge_key", "I", "knowledgeKey", NameLookup("knowledge_name", "knowledge", knowledge_name)),
    ),
    RowCount.COUNTED,
    Framing.BARE,
    "abyssStorages",
    clients=(ClientRange(2207),),
)
# Layout 1 ends with a list of item IDs, which every record holds without a column.
_WAREHOUSE = replace(
    _WAREHOUSE,
    older_layouts=(
        replace(
            _WAREHOUSE,
            tail=(ValueField("item_ids", "I", is_counted_list=True),),
            clients=(ClientRange(2011, 2203),),
        ),
    ),
)


ABYSS_ONE_TABLES: tuple[ValueTable, ...] = (
    _WAREHOUSE,
    _COIN,
    ValueTable(
        "abyssoneequipmentpreset.bss",
        (
            ValueField("equip_slot", "B", "equipSlot", display=equip_slot_text),
            # class_type, unknown_01 (the row's equip_slot), unknown_02, item_key, unknown_07, abyss_coin.
            ValueField("presets", "BBBIiQ", "presets", display=preset_text, is_counted_list=True),
        ),
        RowCount.COUNTED,
        Framing.BARE,
        "equipSlots",
    ),
    ValueTable(
        "abyssmovecost.bss",
        # move_cost, region_key_1, region_key_2.
        (ValueField("moves", "QHH", "moves", display=move_text, is_counted_list=True),),
        RowCount.COUNTED,
        Framing.BARE,
    ),
)
