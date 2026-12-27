"""Layouts of the `.dbss` tables that fit the value tables of `_bss/pabr_values/`: a u32 count and the rows.

Shadow Arena's item, rank point and level tables and the nation war table.
They hold rows up to client 1771 and none from client 1774 on, so every range
is closed and the newest layout's one includes the clients with no rows. Each
file has an `*offset.dbss` index, read by `offsets.py`.
"""

from __future__ import annotations

from _common.client_versions import ClientRange
from _common.territory import territory_name
from _bss.pabr_values.character_position import character_position_text
from _bss.pabr_values.instancefield_names import position_text
from _bss.pabr_values.layout import (
    Framing,
    NameLookup,
    RowCount,
    ValueField,
    ValueTable,
    fields_through,
    without_fields,
)
from _bss.pabr_values.table_fields import Fields, character, item, number, with_layouts


# The x, y and z of a world position.
_POSITION_SIZE = 3


def _rows(file_name: str, *layouts: tuple[Fields, ClientRange]) -> ValueTable:
    """A bare file of counted rows, its layouts newest first."""
    return with_layouts(file_name, layouts, RowCount.COUNTED, framing=Framing.BARE)


def _position(name: str, column: str) -> ValueField:
    return ValueField(name, "f", column, fixed_count=_POSITION_SIZE, list_display=position_text)


_ITEM: Fields = (
    item("item_key", "item"),
    ValueField("item_key_dup", "I"),
    number("price", "I", "price"),
    number("item_type", "B", "itemType"),
    number("default_set", "q", "defaultSet"),
    number("slot_no", "i", "slotNo"),
)

_RANK_POINT: Fields = (
    number("rank", "I", "rank"),
    number("solo_rank_point", "I", "soloRankPoint"),
    number("team_rank_point", "I", "teamRankPoint"),
    number("silver_reward_per_rank", "q", "silverRewardPerRank"),
)
_NO_RANK = without_fields(_RANK_POINT, "rank")
_U32_SILVER: Fields = (
    *fields_through(_NO_RANK, "team_rank_point"),
    number("silver_reward_per_rank", "I", "silverRewardPerRank"),
)

_LEVEL: Fields = (
    number("level", "I", "level"),
    number("need_experience", "q", "needExperience"),
    number("reward_enchant_point", "H", "rewardEnchantPoint"),
)

_NATION_SIEGE: Fields = (
    ValueField("territory_key", "H", "territoryKey", NameLookup("territory_name", "territory", territory_name)),
    ValueField("territory_key_dup", "H"),
    character("spawn_character_key", "spawnCharacter"),
    _position("spawn_position", "spawnPosition"),
    ValueField("sub_spawns", "H3f", "subSpawns", display=character_position_text, is_counted_list=True),
    character("carrier_spawn_character_key", "carrierCharacter"),
    _position("carrier_spawn_position", "carrierPosition"),
)


VALUE_DBSS_TABLES: tuple[ValueTable, ...] = (
    _rows(
        "battleroyaleitem.dbss",
        (_ITEM, ClientRange(1346, 2538)),
        (without_fields(_ITEM, "item_key_dup"), ClientRange(1261, 1341)),
    ),
    _rows(
        "rankingscore.dbss",
        (_RANK_POINT, ClientRange(1346, 2919)),
        (_NO_RANK, ClientRange(1329, 1341)),
        (_U32_SILVER, ClientRange(1318, 1327)),
        (fields_through(_NO_RANK, "team_rank_point"), ClientRange(1304, 1316)),
    ),
    _rows(
        "shadowarenaproficiency.dbss",
        (_LEVEL, ClientRange(1316, 2538)),
        (fields_through(_LEVEL, "need_experience"), ClientRange(1292, 1313)),
    ),
    _rows(
        "nationsiegestatus.dbss",
        (_NATION_SIEGE, ClientRange(1346, 2553)),
        (without_fields(_NATION_SIEGE, "territory_key_dup"), ClientRange(1286, 1341)),
    ),
)
