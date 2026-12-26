"""Layouts of the instance content options that clients before the live one ship.

The Shadow Arena ranked play options (`instancefieldrank_commonoption.bss`),
the content rotation and its contents, the Altar of Blood entry limits
(`instancesavagedefenceoption.bss`), the Savage Rift shop
(`savagedefenceitem.bss`) and the death match. Every range is closed: no live
client has these files.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from .fields import ITEM_KEY
from .instancefield_names import limited_quest_title, message_text, position_text, rotation_text
from .layout import Framing, NameLookup, RowCount, TextRef, ValueField, ValueTable, fields_through, without_fields
from .pvp_names import action_hash_text
from .table_fields import item, number, text, with_layouts


# The content numbers of one rotation (instancefieldrotationoption_bss.md).
_ROTATION_SLOTS = 15
# The x, y and z of a world position.
_POSITION_SIZE = 3


def _action_hash(name: str, column: str) -> ValueField:
    """The `ascii_key_hash` of an action name."""
    return ValueField(name, "I", column, display=action_hash_text)


def _position(name: str, column: str) -> ValueField:
    return ValueField(name, "f", column, fixed_count=_POSITION_SIZE, list_display=position_text)


_RANK_COMMON_OPTION = ValueTable(
    "instancefieldrank_commonoption.bss",
    (
        ValueField("begin_tier", "B", "beginTier"),
        ValueField("max_tier", "B", "maxTier"),
        ValueField("max_tier_point", "I", "maxTierPoint"),
        ValueField("failed_tier_point", "I", "failedTierPoint"),
        ValueField("change_tier_point", "I", "changeTierPoint"),
        ValueField("placement_test", "B", "placementTest"),
    ),
    clients=(ClientRange(1381, 2919),),
)


_ROTATION_RESET = (
    ValueField("reset_day", "B", "resetDay"),
    ValueField("reset_hour", "H", "resetHour"),
    ValueField("reset_minute", "H", "resetMinute"),
)
_ROTATION_OPTION = ValueTable(
    "instancefieldrotationoption.bss",
    (
        *_ROTATION_RESET,
        ValueField("rotation", "I", "rotation", fixed_count=_ROTATION_SLOTS, list_display=rotation_text),
    ),
    clients=(ClientRange(1743, 2553),),
    older_layouts=(
        ValueTable(
            "instancefieldrotationoption.bss",
            (*_ROTATION_RESET, ValueField("unknown_09", "122s")),
            clients=(ClientRange(1737, 1737),),
        ),
    ),
)


# Layout 2 adds the message for a character that is turned away.
_SAVAGE_DEFENCE_OPTION = ValueTable(
    "instancesavagedefenceoption.bss",
    (
        ValueField("limited_character_level", "I", "minLevel"),
        ValueField("limited_quest_group", "H", "questGroup"),
        ValueField(
            "limited_quest_id",
            "H",
            "questId",
            NameLookup("limited_quest_title", "quest", limited_quest_title, is_row_lookup=True),
        ),
        ValueField(
            "limited_quest_string",
            "I",
            text=TextRef(
                "limited_quest_string_kr",
                lookup=NameLookup("limited_quest_text_kr", "message", message_text),
            ),
        ),
    ),
    clients=(ClientRange(1267, 3193),),
)
_SAVAGE_DEFENCE_OPTION = replace(
    _SAVAGE_DEFENCE_OPTION,
    older_layouts=(
        replace(
            _SAVAGE_DEFENCE_OPTION,
            fields=without_fields(_SAVAGE_DEFENCE_OPTION.fields, "limited_quest_string"),
            clients=(ClientRange(1156, 1261),),
        ),
    ),
)


# Layout 1 is the same rows without the PABR magic, string table and trailer.
_SAVAGE_DEFENCE_ITEM = ValueTable(
    "savagedefenceitem.bss",
    (ITEM_KEY, ValueField("price", "q", "price")),
    RowCount.COUNTED,
    count_key="shopItems",
    clients=(ClientRange(805, 3186),),
)
_SAVAGE_DEFENCE_ITEM = replace(
    _SAVAGE_DEFENCE_ITEM,
    older_layouts=(replace(_SAVAGE_DEFENCE_ITEM, framing=Framing.BARE, clients=(ClientRange(435, 794),)),),
)


_DEATH_MATCH_OPTIONS = (
    ValueField("max_player_count", "I", "maxPlayerCount"),
    ValueField("max_point", "I", "maxPoint"),
    ValueField("kill_point", "I", "killPoint"),
    ValueField("max_time", "I", "matchTime"),
    ValueField("protected_time", "I", "protectedTime"),
    ValueField("revival_time", "I", "revivalTime"),
    ValueField("end_state_time", "I", "afterTimeEndState"),
    _action_hash("in_game_action_hash", "inGameAction"),
    _action_hash("fight_start_action_hash", "fightStartAction"),
    _action_hash("winner_action_hash", "winnerAction"),
    _action_hash("respawn_action_hash", "respawnAction"),
    _action_hash("change_class_action_hash", "changeClassAction"),
    ValueField("restrict_join_time", "I", "restrictJoinTime"),
    ValueField("restrict_join_kill_point", "I", "restrictJoinKillPoint"),
    ValueField("silver_per_kill_point", "H", "silverPerKillPoint"),
    ValueField("silver_per_win", "H", "silverPerWin"),
    ValueField("character_exp_per_kill_point", "q", "characterExpPerKillPoint"),
    ValueField("character_exp_per_win", "q", "characterExpPerWin"),
    _position("red_team_start_point", "redTeamStartPoint"),
    _position("blue_team_start_point", "blueTeamStartPoint"),
    ValueField("min_user_count", "I", "minUserCount"),
    ValueField("force_start_wait_time", "I", "forceStartWaitTime"),
    ValueField("forced_exit_penalty_second", "q", "forcedExitPenalty"),
    ValueField("enemy_bonus_kill_point", "I", "enemyBonusKillPoint"),
)


def _death_match_layout(
    clients: ClientRange, fields: tuple[ValueField, ...], rows: RowCount = RowCount.ONE
) -> ValueTable:
    return ValueTable("deathmatchoption.bss", fields, rows, clients=(clients,))


_DEATH_MATCH_OPTION = replace(
    _death_match_layout(
        ClientRange(1881, 2538),
        (ValueField("unknown_00", "H"), ValueField("unknown_02", "H"), *_DEATH_MATCH_OPTIONS),
        RowCount.COUNTED,
    ),
    # Newest first, Layout 6 to Layout 1. The options have no row count up to Layout 5.
    older_layouts=(
        _death_match_layout(
            ClientRange(1493, 1871), (ValueField("unknown_00", "H"), *_DEATH_MATCH_OPTIONS), RowCount.COUNTED
        ),
        _death_match_layout(ClientRange(1433, 1489), _DEATH_MATCH_OPTIONS),
        _death_match_layout(ClientRange(1426, 1430), fields_through(_DEATH_MATCH_OPTIONS, "forced_exit_penalty_second")),
        _death_match_layout(ClientRange(1421, 1421), fields_through(_DEATH_MATCH_OPTIONS, "blue_team_start_point")),
        _death_match_layout(
            ClientRange(1416, 1417),
            without_fields(
                fields_through(_DEATH_MATCH_OPTIONS, "restrict_join_kill_point"), "change_class_action_hash"
            ),
        ),
        _death_match_layout(ClientRange(1409, 1409), fields_through(_DEATH_MATCH_OPTIONS, "winner_action_hash")),
    ),
)


_ROTATION_TYPE = number("instance_field_type", "h", "instanceFieldType")
_ROTATION_REWARD = (
    item("add_reward_item_key", "addRewardItem"),
    number("add_reward_count", "q", "addRewardCount"),
    text("ui_texture_path", "uiTexturePath"),
)
_ROTATION_LAYOUTS = (
    (
        (
            number("index", "i", "index"),
            number("instance_field_mode", "h", "instanceFieldMode"),
            _ROTATION_TYPE,
            number("instance_field_map_key", "h", "instanceFieldMapKey"),
            *_ROTATION_REWARD,
            number("savage_field", "B", "savageField"),
            number("patrigio_island", "B", "patrigioIsland"),
        ),
        ClientRange(1743, 2553),
    ),
    ((_ROTATION_TYPE, *_ROTATION_REWARD), ClientRange(1737, 1737)),
)


INSTANCE_FIELD_TABLES: tuple[ValueTable, ...] = (
    _RANK_COMMON_OPTION,
    _ROTATION_OPTION,
    with_layouts("instancefieldrotation.bss", _ROTATION_LAYOUTS, RowCount.COUNTED, "rotationContents"),
    _SAVAGE_DEFENCE_OPTION,
    _SAVAGE_DEFENCE_ITEM,
    _DEATH_MATCH_OPTION,
)
