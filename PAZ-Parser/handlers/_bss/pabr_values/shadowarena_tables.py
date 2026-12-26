"""Layouts of the Shadow Arena and crew match option tables that fit the PABR value tables.

The files are gone from the live client: the last clients with them are in
each doc's Versions. `shadowarenaattendance.bss` and `sessionleveloption.bss`
hold two lists each and have their own handlers, the duel tournament is in
`pvp_tables.py`. The layout numbers in the comments are those of the docs.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import replace

from _common.character import character_name
from _common.class_type import class_name
from _common.client_versions import ClientRange
from _common.instance_field import instance_field_name
from _common.rate import rate_percent
from .guild_names import number_list_text, reward_item_text
from .hardcore_names import class_list_text
from .layout import Framing, NameLookup, RowCount, TextRef, ValueField, ValueTable, fields_through, without_fields
from .shadowarena_names import (
    action_text,
    field_map_key_text,
    float_list_text,
    float_text,
    tutorial_class_name,
    tutorial_class_text,
)


Fields = tuple[ValueField, ...]


def _number(name: str, fmt: str, column: str, display: Callable[[int], str] | None = None) -> ValueField:
    return ValueField(name, fmt, column, display=display)


def _float(name: str, column: str) -> ValueField:
    return ValueField(name, "f", column, display=float_text)


def _action(name: str, column: str) -> ValueField:
    """The `ascii_key_hash` of an action name."""
    return ValueField(name, "I", column, display=action_text)


def _character(name: str, column: str) -> ValueField:
    """A u16 character key and its LOC type 6 name, stored as `<role>_character_name`."""
    name_field = name.replace("character_key", "character_name")
    return ValueField(name, "H", f"{column}Id", NameLookup(name_field, column, character_name))


def _text(name: str, column: str) -> ValueField:
    """A string-table index `<name>_ref`; the record keeps its string as `<name>`."""
    return ValueField(f"{name}_ref", "I", text=TextRef(name, column))


def _classes(name: str, column: str) -> ValueField:
    """A u32-counted list of u8 class types."""
    return ValueField(name, "B", column, is_counted_list=True, list_display=class_list_text)


def _color(name: str, column: str) -> ValueField:
    """Four f32 without a count: the RGB of the sheet and a fourth value."""
    return ValueField(name, "f", column, fixed_count=4, list_display=float_list_text)


def _rewards(name: str, column: str) -> ValueField:
    """A u32-counted list of (u32 item key, i64 item count)."""
    return ValueField(name, "Iq", column, display=reward_item_text, is_counted_list=True)


def _retyped(fields: Fields, name: str, fmt: str) -> Fields:
    """`fields` with `name` stored as `fmt`, for a layout that holds it in another number type."""
    return tuple(replace(field, fmt=fmt) if field.name == name else field for field in fields)


def _with_layouts(
    file_name: str,
    layouts: tuple[tuple[Fields, ClientRange], ...],
    rows: RowCount = RowCount.ONE,
    count_key: str = "count",
    framing: Framing = Framing.PABR,
) -> ValueTable:
    """The table of `layouts`, newest first, each its fields and the clients it reads."""
    newest, *older = (
        ValueTable(file_name, fields, rows, framing, count_key, clients=(clients,)) for fields, clients in layouts
    )
    return replace(newest, older_layouts=tuple(older))


_GAME_OPTION: Fields = (
    _character("lobby_background_character_key", "lobbyCharacter"),
    _character("lobby_background_character_key_2", "lobbyCharacter2"),
    _number("base_item_point", "I", "baseItemPoint"),
    _number("start_weather_1", "I", "startWeather1"),
    _float("start_weather_2", "startWeather2"),
    _number("revival_time", "q", "revivalTime"),
    _action("game_start_action_hash", "gameStartAction"),
    _action("revival_action_hash", "revivalAction"),
    _number("game_auto_exit_sec", "I", "gameAutoExitTime"),
    _number("game_auto_exit_alert_sec", "I", "gameAutoExitAlertTime"),
    _float("cross_hair_range", "crossHairRange"),
    _float("lock_on_max_distance", "lockOnMaxDistance"),
    _number("random_party_time_out", "q", "randomPartyTimeOut"),
    _number("circle_hp_regen_time", "q", "circleHpRegenTime"),
    _number("circle_hp_regen_ratio", "I", "circleHpRegenRatio", rate_percent),
    _float("pc_shadow_move_tr_send_term", "moveSendTerm"),
    _float("pc_shadow_rotation_tr_send_term", "rotationSendTerm"),
    ValueField("unknown_50", "f", fixed_count=8),
    _number("bot_game_level_max", "I", "botGameMaxLevel"),
)
# Layouts 5 to 1 hold one lobby character.
_ONE_LOBBY_CHARACTER = without_fields(_GAME_OPTION, "lobby_background_character_key_2")
_GAME_OPTION_LAYOUTS = (
    (_GAME_OPTION, ClientRange(1358, 2538)),
    (without_fields(_GAME_OPTION, "unknown_50"), ClientRange(1351, 1355)),
    (fields_through(_GAME_OPTION, "pc_shadow_rotation_tr_send_term"), ClientRange(1341, 1348)),
    (fields_through(_GAME_OPTION, "random_party_time_out"), ClientRange(1338, 1340)),
    (fields_through(_GAME_OPTION, "lock_on_max_distance"), ClientRange(1321, 1335)),
    (fields_through(_ONE_LOBBY_CHARACTER, "cross_hair_range"), ClientRange(1319, 1319)),
    (fields_through(_ONE_LOBBY_CHARACTER, "game_auto_exit_alert_sec"), ClientRange(1309, 1318)),
    (fields_through(_ONE_LOBBY_CHARACTER, "revival_action_hash"), ClientRange(1256, 1304)),
    (fields_through(_ONE_LOBBY_CHARACTER, "start_weather_2"), ClientRange(1239, 1250)),
    (fields_through(_ONE_LOBBY_CHARACTER, "base_item_point"), ClientRange(1226, 1230)),
)


_PROFICIENCY: Fields = (
    _number("buy_proficiency_item_limit_level", "I", "proficiencyItemLevelLimit"),
    _number("random_proficience_experience_min", "q", "randomProficiencyMin"),
    _number("random_proficience_experience_max", "q", "randomProficiencyMax"),
    _number("smuggler_take_in_count", "H", "smugglerTakeIn"),
    _number("smuggler_take_out_count", "H", "smugglerTakeOut"),
    _number("smuggler_random_take_count", "H", "smugglerRandomTake"),
    _number("smuggler_random_reroll_fee", "q", "smugglerRerollFee"),
    _number("reward_silver_per_kill", "H", "silverPerKill"),
    ValueField("need_enchant_skill_points", "I", "enchantSkillPoints", fixed_count=5, list_display=number_list_text),
    _number("pc_room_character_add_exp", "I", "pcRoomExp"),
    _number("pc_room_add_silver", "I", "pcRoomSilver"),
    _number("account_level_exp_param_1", "I", "accountLevelExp1"),
    _number("account_level_exp_param_2", "I", "accountLevelExp2"),
    ValueField("ping_output_values_in_ui", "H", "pingValues", fixed_count=4, list_display=number_list_text),
    _number("need_enchant_skill_clear_silver", "q", "enchantSkillResetSilver"),
    _number("boost_add_character_exp", "I", "boostExp"),
    _number("boost_add_silver", "I", "boostSilver"),
    ValueField("unknown_64", "I"),
    _number("spectate_silver_per_kill", "H", "spectateSilver"),
    _number("winner_silver_per_spectate", "H", "winnerSilver"),
    _number("clan_select_pos_cool_time", "q", "clanPositionCoolTime"),
    _character("clan_select_pos_character_key", "clanPositionCharacter"),
    _number("awakening_reduce_skill_point", "I", "awakeningSkillPoint"),
    _number("rival_alert_distance", "I", "rivalAlertDistance"),
    _number("combo_count_reset_time", "q", "comboResetTime"),
    _number("new_account_free_hero_use_time", "q", "freeHeroTime"),
    _number("team_revive_tomb_basic_time", "I", "tombBasicTime"),
    _number("team_revive_tomb_time", "I", "tombTime"),
    _float("team_self_revive_tomb_time", "tombSelfTime"),
    _number("team_revive_tomb_death_penalty_time", "I", "tombDeathPenalty"),
    _classes("hidden_class_types", "hiddenClasses"),
    _color("classify_color_party", "partyColor"),
    _color("classify_color_enemy", "enemyColor"),
    _number("tournament_limit_game_count", "H", "tournamentGameLimit"),
    _number("max_acc_level_limit", "I", "accountLevelLimit"),
    _number("force_auto_bot_match_count", "I", "botMatchCount"),
    _number("beginner_game_count", "H", "beginnerGameCount"),
    _classes("beginner_class_types", "beginnerClasses"),
    _float("interpolation_start", "interpolationStart"),
    _float("interpolation_rate", "interpolationRate"),
    _float("interpolation_max", "interpolationMax"),
)
# Up to client 1649 no interpolation, up to 1622 a u32 self-revive time, up to
# 1590 no account level limit, up to 1579 a u16 bot match count.
_NO_INTERPOLATION = fields_through(_PROFICIENCY, "beginner_class_types")
_U32_SELF_REVIVE = _retyped(_NO_INTERPOLATION, "team_self_revive_tomb_time", "I")
_NO_ACCOUNT_LIMIT = without_fields(_U32_SELF_REVIVE, "max_acc_level_limit")
_U16_BOT_MATCHES = _retyped(_NO_ACCOUNT_LIMIT, "force_auto_bot_match_count", "H")
_NO_DEATH_PENALTY = without_fields(_U16_BOT_MATCHES, "team_revive_tomb_death_penalty_time")
_ONE_TOMB_TIME = without_fields(_NO_DEATH_PENALTY, "team_revive_tomb_basic_time", "team_self_revive_tomb_time")
_U16_SKILL_POINTS = _retyped(_ONE_TOMB_TIME, "need_enchant_skill_points", "H")
_PROFICIENCY_LAYOUTS = (
    (_PROFICIENCY, ClientRange(1659, 2538)),
    # Layout 22 twice: the same bytes, with the self-revive time as f32, then as u32.
    (_NO_INTERPOLATION, ClientRange(1628, 1649)),
    (_U32_SELF_REVIVE, ClientRange(1594, 1622)),
    (_NO_ACCOUNT_LIMIT, ClientRange(1584, 1590)),
    (_U16_BOT_MATCHES, ClientRange(1547, 1579)),
    (fields_through(_U16_BOT_MATCHES, "force_auto_bot_match_count"), ClientRange(1519, 1537)),
    (fields_through(_U16_BOT_MATCHES, "tournament_limit_game_count"), ClientRange(1459, 1509)),
    (fields_through(_U16_BOT_MATCHES, "classify_color_enemy"), ClientRange(1453, 1453)),
    (fields_through(_NO_DEATH_PENALTY, "classify_color_enemy"), ClientRange(1450, 1450)),
    (fields_through(_ONE_TOMB_TIME, "hidden_class_types"), ClientRange(1439, 1445)),
    (fields_through(_ONE_TOMB_TIME, "team_revive_tomb_time"), ClientRange(1430, 1433)),
    (fields_through(_ONE_TOMB_TIME, "new_account_free_hero_use_time"), ClientRange(1426, 1426)),
    (fields_through(_ONE_TOMB_TIME, "combo_count_reset_time"), ClientRange(1421, 1421)),
    (fields_through(_ONE_TOMB_TIME, "rival_alert_distance"), ClientRange(1405, 1417)),
    (fields_through(_ONE_TOMB_TIME, "awakening_reduce_skill_point"), ClientRange(1390, 1401)),
    (fields_through(_ONE_TOMB_TIME, "winner_silver_per_spectate"), ClientRange(1379, 1386)),
    (fields_through(_ONE_TOMB_TIME, "unknown_64"), ClientRange(1366, 1372)),
    (fields_through(_ONE_TOMB_TIME, "boost_add_silver"), ClientRange(1360, 1364)),
    (fields_through(_ONE_TOMB_TIME, "need_enchant_skill_clear_silver"), ClientRange(1355, 1358)),
    (fields_through(_U16_SKILL_POINTS, "pc_room_add_silver"), ClientRange(1351, 1351)),
    (fields_through(_U16_SKILL_POINTS, "need_enchant_skill_points"), ClientRange(1316, 1348)),
    (fields_through(_ONE_TOMB_TIME, "smuggler_random_reroll_fee"), ClientRange(1313, 1313)),
    (fields_through(_ONE_TOMB_TIME, "smuggler_take_out_count"), ClientRange(1304, 1311)),
    (fields_through(_ONE_TOMB_TIME, "random_proficience_experience_max"), ClientRange(1292, 1292)),
)


_CHARACTER_PATHS: Fields = (
    ValueField("class_type", "B", "classType", NameLookup("class_name", "playerClass", class_name)),
    ValueField("class_type_dup", "B"),
    _number("level_of_difficulty", "B", "difficulty"),
    _text("attack_type_kr", "attackType"),
    _text("main_weapon_type_kr", "mainWeapon"),
    _text("sub_weapon_type_kr", "subWeapon"),
    _text("full_slot_icon", "fullSlotIcon"),
    _text("big_slot_icon", "bigSlotIcon"),
    _text("small_slot_icon", "smallSlotIcon"),
    _text("lobby_illustrate", "lobbyIllustrate"),
    _text("result_icon", "resultIcon"),
    _text("basic_skin_icon", "basicSkinIcon"),
    _text("basic_weapon_skin_icon", "basicWeaponSkinIcon"),
    _text("url_class_skill_guide", "skillGuideUrl"),
    _text("character_select", "characterSelect"),
    _text("hud_character_select", "hudCharacterSelect"),
    _text("compass_character_icon", "compassIcon"),
    _text("character_stats_icon", "statsIcon"),
)
_NO_WEAPON_SKIN = without_fields(_CHARACTER_PATHS, "basic_weapon_skin_icon_ref")
_NO_WEAPON_TEXT = without_fields(
    _NO_WEAPON_SKIN, "attack_type_kr_ref", "main_weapon_type_kr_ref", "sub_weapon_type_kr_ref", "full_slot_icon_ref"
)
_ONE_CLASS_TYPE = without_fields(_NO_WEAPON_TEXT, "class_type_dup", "level_of_difficulty")
_CHARACTER_PATH_LAYOUTS = (
    (_CHARACTER_PATHS, ClientRange(1506, 2923)),
    (fields_through(_CHARACTER_PATHS, "compass_character_icon_ref"), ClientRange(1504, 1504)),
    (fields_through(_CHARACTER_PATHS, "hud_character_select_ref"), ClientRange(1500, 1500)),
    (fields_through(_CHARACTER_PATHS, "character_select_ref"), ClientRange(1459, 1493)),
    (fields_through(_CHARACTER_PATHS, "url_class_skill_guide_ref"), ClientRange(1426, 1453)),
    (fields_through(_NO_WEAPON_SKIN, "url_class_skill_guide_ref"), ClientRange(1386, 1421)),
    (fields_through(_NO_WEAPON_TEXT, "url_class_skill_guide_ref"), ClientRange(1366, 1381)),
    (fields_through(_ONE_CLASS_TYPE, "url_class_skill_guide_ref"), ClientRange(1363, 1364)),
    (fields_through(_ONE_CLASS_TYPE, "basic_skin_icon_ref"), ClientRange(1358, 1360)),
    (fields_through(_ONE_CLASS_TYPE, "result_icon_ref"), ClientRange(1348, 1355)),
    (fields_through(_ONE_CLASS_TYPE, "lobby_illustrate_ref"), ClientRange(1346, 1346)),
)


_SCORE: Fields = (
    *(_number(f"kill_point_solo_param_{number}", "I", f"killPointSolo{number}") for number in (1, 2, 3)),
    _number("live_time_solo_point_param_1", "I", "livePointSolo1"),
    _number("live_time_solo_point_param_2", "I", "livePointSolo2"),
    _number("live_time_solo_max_point_1", "I", "liveMaxSolo1"),
    _number("live_time_solo_point_param_3", "I", "livePointSolo3"),
    _number("live_time_solo_point_param_4", "I", "livePointSolo4"),
    _number("live_time_solo_max_point_not_1", "I", "liveMaxSoloNot1"),
    *(_number(f"kill_point_team_param_{number}", "I", f"killPointTeam{number}") for number in (1, 2, 3, 4, 5)),
    _number("live_time_team_point_param_1", "I", "livePointTeam1"),
    _number("live_time_team_point_param_2", "I", "livePointTeam2"),
    _number("live_time_team_max_point", "I", "liveMaxTeam"),
    *(_number(f"team_point_rate_{number}", "I", f"teamPointRate{number}", rate_percent) for number in (1, 2, 3)),
    *(_number(f"total_rank_point_param_{number}", "I", f"totalRankPoint{number}") for number in (1, 2, 3)),
    _number("rank_apply_game_count", "I", "rankGameCount"),
    _number("rank_average_point_apply_game_count", "I", "rankAverageGameCount"),
    _number("rank_point_entering_lowest_room", "I", "lowestRoomPoint"),
    _number("rank_point_entering_lowest_room_constant", "I", "lowestRoomConstant"),
)
_NO_LOWEST_ROOM = fields_through(_SCORE, "rank_average_point_apply_game_count")
_SCORE_LAYOUTS = (
    (_SCORE, ClientRange(1372, 2919)),
    (fields_through(_SCORE, "rank_point_entering_lowest_room"), ClientRange(1366, 1366)),
    ((*_NO_LOWEST_ROOM, ValueField("not_create_bot_over_session_level", "B")), ClientRange(1363, 1363)),
    # Client 1364 has this layout too, after the one build with the u8.
    (_NO_LOWEST_ROOM, ClientRange(1338, 1360)),
    (
        without_fields(
            _NO_LOWEST_ROOM,
            "kill_point_solo_param_2",
            "kill_point_solo_param_3",
            "kill_point_team_param_3",
            "kill_point_team_param_4",
            "kill_point_team_param_5",
        ),
        ClientRange(1304, 1335),
    ),
)


_CREW_MATCH_OPTION: Fields = (
    _number("max_point", "I", "maxPoint"),
    _number("kill_point", "I", "killPoint"),
    _number("max_time", "I", "maxTime"),
    _number("revival_time", "I", "revivalTime"),
    _number("end_state_time", "I", "afterTimeEndState"),
    _number("restrict_join_time", "I", "restrictJoinTime"),
    _number("restrict_join_kill_point", "I", "restrictJoinKillPoint"),
    _number("force_start_wait_time", "I", "forceStartWaitTime"),
    _number("enemy_bonus_kill_point", "I", "enemyBonusKillPoint"),
    _action("winner_action_hash", "winnerAction"),
    _action("loser_action_hash", "loserAction"),
    _rewards("winner_rewards", "victoryRewards"),
    _rewards("loser_rewards", "defeatRewards"),
)


_CHAMPION_MATCH_OPTION: Fields = (
    _number("tier_enter_limit", "B", "tierEnterLimit"),
    _number("tier_point_bonus_rate", "I", "tierPointBonus", rate_percent),
    _number("spectate_silver_bonus_rate", "I", "spectateSilverBonus", rate_percent),
    _number("champion_match_kill_point", "I", "killPoint"),
    _number("notify_ready_user_count", "I", "notifyReadyPlayers"),
    ValueField(
        "instance_field_map_key",
        "H",
        "instanceFieldKey",
        NameLookup("instance_field_name", "instanceField", instance_field_name),
        display=field_map_key_text,
    ),
)


_TUTORIAL_CLASS = ValueField(
    "tutorial_class_type",
    "B",
    "classType",
    NameLookup("class_name", "playerClass", tutorial_class_name),
    display=tutorial_class_text,
)
_TUTORIAL_FLOW: Fields = (
    _TUTORIAL_CLASS,
    _number("tuto_text_delay", "q", "tutorialTextDelay"),
    _number("tuto_forced_exit_time", "q", "tutorialForcedExitTime"),
    _number("tuto_click_delay", "q", "tutorialClickDelay"),
)
# Layouts 2 and 1 hold two of the three times, 0 on every client, so nothing tells which.
_TWO_TIMES: Fields = (ValueField("unknown_01", "q"), ValueField("unknown_09", "q"))
_TUTORIAL_FLOW_LAYOUTS = (
    (_TUTORIAL_FLOW, ClientRange(1636, 2538)),
    ((_TUTORIAL_CLASS, *_TWO_TIMES), ClientRange(1529, 1628)),
    (_TWO_TIMES, ClientRange(1416, 1524)),
)


SHADOW_ARENA_TABLES: tuple[ValueTable, ...] = (
    _with_layouts("shadowarenagameoption.bss", _GAME_OPTION_LAYOUTS),
    _with_layouts("shadowarenaproficiencyoption.bss", _PROFICIENCY_LAYOUTS),
    _with_layouts("sa_characterfilepath.bss", _CHARACTER_PATH_LAYOUTS, RowCount.COUNTED, "shadowArenaHeroes"),
    _with_layouts("scoreoption.bss", _SCORE_LAYOUTS),
    ValueTable("crewmatchoption.bss", _CREW_MATCH_OPTION, clients=(ClientRange(1493, 2907),)),
    # The file name spells it `shadowarean`.
    ValueTable("shadowareanchampionmatchoption.bss", _CHAMPION_MATCH_OPTION, clients=(ClientRange(1474, 2923),)),
    _with_layouts("shadowarenatutorialflowoption.dbss", _TUTORIAL_FLOW_LAYOUTS, framing=Framing.BARE),
)
