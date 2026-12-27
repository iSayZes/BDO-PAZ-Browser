"""Layouts of the monster and world tables that fit the PABR value tables.

Each file's doc is `docs/file-formats/bss/<stem>_bss.md`. The field names of
`bloodaltar.bss`, `treasureinfostaicstatusmanager.bss` and
`magnuseasyteleport.bss` follow the getters of the client Lua, those of
`bdobatchsummonmonsterss.bss` and `reusegroup.bss` the version 1784
server datasheets.
"""

from __future__ import annotations

from dataclasses import replace

from _common.character import character_name
from _common.client_versions import ClientRange
from _common.item_key import item_key_icon_path, item_key_text_tagged, item_name_tagged
from _common.knowledge import knowledge_name
from _common.node import node_name
from _common.town import town_name
from .fields import CHARACTER_KEY, with_narrow_keys
from .layout import IconLookup, NameLookup, RowCount, TextRef, ValueField, ValueTable, unknown_fields, without_fields
from .names import item_icon_path, packed_quest_text, packed_quest_title
from .rosewar_names import game_key_text
from .world_names import item_key_entry_text, reward_entry_text, single_reward_entry


# item_enchant_key, 4 alignment bytes, item_count (bloodaltar_bss.md, Reward Entry).
_REWARD_ENTRY = "I4sQ"


def _item_enchant_key(name: str) -> ValueField:
    """An `enchant_level << 24 | item_id` key with its icon and name."""
    return ValueField(
        name,
        "I",
        "itemId",
        NameLookup("item_name", "item", item_key_text_tagged, is_tagged=True),
        IconLookup("icon_path", "icon", item_key_icon_path),
    )


def _rewards(name: str, column: str) -> ValueField:
    return ValueField(name, _REWARD_ENTRY, column, display=reward_entry_text, is_counted_list=True)


# The BatchSummonMonsterStaticStatus members of the decompiled version 1784 server code.
_BATCH_SUMMON_FIELDS: tuple[ValueField, ...] = (
    ValueField("summon_key", "I", "summonKey"),
    ValueField(
        "item_key",
        "I",
        "summonItemId",
        NameLookup("item_name", "summonItem", item_name_tagged, is_tagged=True),
        IconLookup("icon_path", "icon", item_icon_path),
    ),
    ValueField("summon_level", "I", "summonLevel"),
    ValueField("added_dd", "f", "addedDd"),
    ValueField("added_pv", "f", "addedPv"),
    ValueField("added_dv", "f", "addedDv"),
    ValueField("added_hit", "f", "addedHit"),
    ValueField("added_hp", "f", "addedHp"),
)
_BATCH_SUMMON_CHARACTER = ValueField(
    "character_key", "I", "monsterId", NameLookup("character_name", "monster", character_name)
)
_BATCH_SUMMON_NARROW_CHARACTER = replace(_BATCH_SUMMON_CHARACTER, fmt="H")
# Layout 3 has a u16 character key. Layout 2 has an f32 after added_hp, and
# Layout 1 a u32 equal to the row count before it (bdobatchsummonmonsterss_bss.md).
_BATCH_SUMMON_LAYOUT_2 = ValueTable(
    "bdobatchsummonmonsterss.bss",
    (*_BATCH_SUMMON_FIELDS, ValueField("unknown_after_added_hp", "f"), _BATCH_SUMMON_NARROW_CHARACTER),
    RowCount.COUNTED,
    clients=(ClientRange(1762, 2932),),
)
_BATCH_SUMMON = with_narrow_keys(
    replace(
        _BATCH_SUMMON_LAYOUT_2,
        fields=(*_BATCH_SUMMON_FIELDS, _BATCH_SUMMON_CHARACTER),
        older_layouts=(
            _BATCH_SUMMON_LAYOUT_2,
            replace(_BATCH_SUMMON_LAYOUT_2, head=unknown_fields((0x04, "I")), clients=(ClientRange(1743, 1759),)),
        ),
    ),
    2935,
)

_IS_EXPIRED_IN_OFFLINE = ValueField("is_expired_in_offline", "B", "isExpiredInOffline")
# Layout 1 has a u16 key and the highest key after the rows (reusegroup_bss.md).
_REUSE_GROUP_LAYOUT_1 = ValueTable(
    "reusegroup.bss",
    (ValueField("reuse_group", "H", "reuseGroup"), _IS_EXPIRED_IN_OFFLINE),
    RowCount.COUNTED,
    count_key="reuseGroups",
    tail=(ValueField("max_reuse_group", "H"),),
    clients=(ClientRange(1187, 3235),),
)
_REUSE_GROUP = replace(
    _REUSE_GROUP_LAYOUT_1,
    fields=(ValueField("reuse_group", "I", "reuseGroup"), _IS_EXPIRED_IN_OFFLINE),
    tail=(),
    clients=(ClientRange(3242),),
    older_layouts=(_REUSE_GROUP_LAYOUT_1,),
)


_FIND_PLAYER_MAX_RADIUS = ValueField("find_player_max_radius", "I", "findPlayerMaxRadius")

_BLOOD_ALTAR = ValueTable(
    "bloodaltar.bss",
    (
        ValueField("stage_key", "I", "stageKey"),
        ValueField("unknown_str_ref_04", "I", text=TextRef("unknown_str_04_kr")),
        ValueField("unknown_str_ref_08", "I", text=TextRef("unknown_str_08_kr")),
        ValueField("boss_texture_ref", "I", text=TextRef("boss_texture", "bossTexture")),
        ValueField("match_min_offence", "f", "matchMinOffence"),
        ValueField("match_min_defence", "f", "matchMinDefence"),
        ValueField("recommended_offence", "f", "recommendedOffence"),
        ValueField("recommended_defence", "f", "recommendedDefence"),
        _rewards("first_rewards", "firstRewards"),
        _rewards("weekly_rewards", "weeklyRewards"),
    ),
    RowCount.COUNTED,
    count_key="stages",
    # The Options structure before the stage count (bloodaltar_bss.md).
    head=unknown_fields((0x00, "I"), (0x04, "I"), (0x08, "I"), (0x0C, "H")),
    clients=(ClientRange(3473),),
)
# Layout 1 stores one weekly item key, then one first clear item key, in place of the two lists.
_BLOOD_ALTAR = replace(
    _BLOOD_ALTAR,
    older_layouts=(
        replace(
            _BLOOD_ALTAR,
            fields=(
                *without_fields(_BLOOD_ALTAR.fields, "first_rewards", "weekly_rewards"),
                ValueField("weekly_rewards", "I", convert=single_reward_entry),
                ValueField("first_rewards", "I", convert=single_reward_entry),
            ),
            clients=(ClientRange(3283, 3464),),
        ),
    ),
)

_MAGNUS_TELEPORT = ValueTable(
    "magnuseasyteleport.bss",
    (
        ValueField("waypoint_key", "H", "nodeKey", NameLookup("node_name", "node", node_name)),
        ValueField("x", "f", "x"),
        ValueField("y", "f", "y"),
        ValueField("z", "f", "z"),
        ValueField("name_ref", "I", text=TextRef("name_key", "nameKey", NameLookup("name", "name", game_key_text))),
        ValueField(
            "mental_card_key",
            "I",
            "knowledgeKey",
            NameLookup("knowledge_name", "knowledge", knowledge_name),
        ),
        ValueField("unknown_16", "Q"),
        ValueField("region_key", "H", "regionKey", NameLookup("region_name", "region", town_name)),
    ),
    RowCount.COUNTED,
    count_key="teleports",
    clients=(ClientRange(3144),),
)
_MAGNUS_TELEPORT = replace(
    _MAGNUS_TELEPORT,
    older_layouts=(
        replace(
            _MAGNUS_TELEPORT,
            fields=without_fields(_MAGNUS_TELEPORT.fields, "mental_card_key"),
            clients=(ClientRange(2421, 3133),),
        ),
    ),
)


WORLD_TABLES: tuple[ValueTable, ...] = (
    with_narrow_keys(
        ValueTable(
            "monstermanager.bss",
            (
                CHARACTER_KEY,
                ValueField("target_monster_max_radius", "I", "targetMonsterMaxRadius"),
                _FIND_PLAYER_MAX_RADIUS,
            ),
            RowCount.COUNTED,
        ),
        1937,
    ),
    with_narrow_keys(
        ValueTable("monsterselfmanager.bss", (CHARACTER_KEY, _FIND_PLAYER_MAX_RADIUS), RowCount.COUNTED),
        2000,
    ),
    _BATCH_SUMMON,
    _BLOOD_ALTAR,
    ValueTable(
        "treasureinfostaicstatusmanager.bss",
        (
            _item_enchant_key("item_enchant_key"),
            ValueField("puzzle_key", "H", "puzzleKey"),
            ValueField(
                "desc_ref",
                "I",
                text=TextRef("desc_key", "descKey", NameLookup("desc", "description", game_key_text)),
            ),
            ValueField(
                "core_material_item_enchant_keys",
                "I",
                "coreMaterials",
                display=item_key_entry_text,
                is_counted_list=True,
            ),
            ValueField(
                "quest_no",
                "I",
                "questId",
                NameLookup("quest_title", "quest", packed_quest_title),
                display=packed_quest_text,
            ),
            ValueField("texture_id_ref", "I", text=TextRef("texture_id", "textureId")),
            ValueField("is_hunting", "B", "isHunting"),
        ),
        RowCount.COUNTED,
        count_key="treasures",
    ),
    _MAGNUS_TELEPORT,
    _REUSE_GROUP,
)
