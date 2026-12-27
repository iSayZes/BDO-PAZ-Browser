"""Layouts of the battle royale (Shadow Arena) tables that hold rows up to client 1771.

Client 1774 emptied all of them and client 2538 or 2923 is the last with the
files, so every range is closed and the newest layout's one includes the
clients with no rows. The layout numbers in the docs count from the oldest.
"""

from __future__ import annotations

from _common.client_versions import ClientRange
from .battleroyale_names import day_time_text, skills_text
from .guild_names import reward_item_text
from .instancefield_names import position_text
from .layout import RowCount, TextRef, ValueField, ValueTable, fields_through, without_fields
from .table_fields import CLASS_TYPE, Fields, character, f32, item, number, text, with_layouts


# The x, y and z of a world position.
_POSITION_SIZE = 3


def _day_times(day_fmt: str) -> ValueField:
    """A counted list of (day, start hour, end hour)."""
    return ValueField("day_times", f"{day_fmt}ii", "dayTimes", display=day_time_text, is_counted_list=True)


def _nation(fmt: str) -> ValueField:
    return number("nation_type", fmt, "nationType")


_TIME_LAYOUTS = (
    ((_nation("B"), _day_times("B")), ClientRange(1346, 2538)),
    ((_nation("B"), _day_times("I")), ClientRange(1149, 1341)),
    ((_nation("I"), _day_times("I")), ClientRange(1102, 1144)),
)


_REGION: Fields = (
    number("instance_field_map_key", "H", "instanceFieldMapKey"),
    ValueField("wait_pos", "f", "waitPosition", fixed_count=_POSITION_SIZE, list_display=position_text),
    number("min_user", "H", "minUserCount"),
    number("max_user", "H", "maxPlayerCount"),
    f32("wait_range", "waitRange"),
    number("proficiency_min_level", "I", "proficiencyMinLevel"),
    number("display_max_user", "H", "displayMaxPlayers"),
    f32("move_restrict_range", "moveRestrictRange"),
    number("last_phase_time", "q", "lastPhaseTime"),
    number("start_shop_point", "i", "startShopPoint"),
    number("is_camp", "B", "isCamp"),
)
_REGION_U16_LEVEL: Fields = (
    *fields_through(_REGION, "wait_range"),
    number("proficiency_min_level", "H", "proficiencyMinLevel"),
)
_REGION_LAYOUTS = (
    (_REGION, ClientRange(1524, 2538)),
    (fields_through(_REGION, "move_restrict_range"), ClientRange(1421, 1519)),
    (fields_through(_REGION, "display_max_user"), ClientRange(1340, 1417)),
    (fields_through(_REGION, "proficiency_min_level"), ClientRange(1329, 1338)),
    (_REGION_U16_LEVEL, ClientRange(1292, 1327)),
)


_LOOT_BOX: Fields = (
    item("drop_item_key", "dropItem"),
    item("change_item_key", "changeItem"),
    item("change_item_key_from_player_drop", "changeItemPlayerDrop"),
)
_LOOT_BOX_LAYOUTS = (
    (_LOOT_BOX, ClientRange(1381, 2538)),
    (fields_through(_LOOT_BOX, "change_item_key"), ClientRange(1316, 1379)),
)


# Each entry is the `ascii_key_hash` of a switch name and the name's string index.
_EFFECT_SWITCHES = ValueField(
    "effect_switches", "II", text=TextRef("effect_switch_names", "effectSwitches"), is_counted_list=True
)
_EFFECT_SWITCH: Fields = (
    number("battle_point", "I", "battlePoint"),
    _EFFECT_SWITCHES,
    text("character_name_color", "characterNameColor"),
    number("bot_survival_time", "q", "botSurvivalTime"),
)
_EFFECT_SWITCH_LAYOUTS = (
    (_EFFECT_SWITCH, ClientRange(1430, 2538)),
    (fields_through(_EFFECT_SWITCH, "character_name_color_ref"), ClientRange(1261, 1426)),
    (fields_through(_EFFECT_SWITCH, "effect_switches"), ClientRange(1167, 1256)),
)


_SKILL: Fields = (
    CLASS_TYPE,
    f32("cam_max_distance", "cameraMaxDistance"),
    f32("fov", "cameraFov"),
    f32("lock_on_cam_distance", "lockOnCameraDistance"),
    f32("lock_on_fov", "lockOnFov"),
    f32("restricted_sight_distance", "restrictedSightDistance"),
    f32("restricted_sight_angle", "restrictedSightAngle"),
    f32("restricted_sight_position", "restrictedSightPosition"),
    f32("restricted_sight_basic", "restrictedSightBasic"),
    ValueField("skill_nos", "H", "learnedSkills", is_counted_list=True, list_display=skills_text),
    ValueField("basic_items", "II", "basicItems", display=reward_item_text, is_counted_list=True),
    f32("cam_default_distance", "cameraDefaultDistance"),
    f32("cam_default_pos_x", "cameraDefaultX"),
    f32("cam_default_pos_y", "cameraDefaultY"),
)
_SKILL_ONE_SIGHT = without_fields(
    _SKILL, "restricted_sight_angle", "restricted_sight_position", "restricted_sight_basic"
)
_SKILL_NO_SIGHT = without_fields(_SKILL_ONE_SIGHT, "restricted_sight_distance")
_SKILL_LAYOUTS = (
    (_SKILL, ClientRange(1504, 2538)),
    (_SKILL_ONE_SIGHT, ClientRange(1500, 1500)),
    (_SKILL_NO_SIGHT, ClientRange(1493, 1493)),
    (fields_through(_SKILL_NO_SIGHT, "basic_items"), ClientRange(1329, 1489)),
    (fields_through(_SKILL, "lock_on_fov"), ClientRange(1319, 1327)),
    (fields_through(_SKILL, "fov"), ClientRange(1016, 1318)),
)


# Seven voice columns in the source sheet; the eight bytes of clients 1355 to 1358 fit no split of them.
_VOICE: Fields = (CLASS_TYPE, *(ValueField(f"unknown_{offset:02x}", "H") for offset in (1, 3, 5, 7)))


def _rows(file_name: str, fields: Fields, clients: ClientRange, count_key: str = "count") -> ValueTable:
    """A table with one layout of counted rows."""
    return with_layouts(file_name, ((fields, clients),), RowCount.COUNTED, count_key)


BATTLE_ROYALE_TABLES: tuple[ValueTable, ...] = (
    with_layouts("battleroyaletime.bss", _TIME_LAYOUTS, RowCount.COUNTED),
    with_layouts("battleroyaleregioninfostaticstatus.bss", _REGION_LAYOUTS, RowCount.COUNTED),
    with_layouts("battleroyaleitemlootbox.bss", _LOOT_BOX_LAYOUTS, RowCount.COUNTED),
    with_layouts("battleroyaleeffectswitch.bss", _EFFECT_SWITCH_LAYOUTS, RowCount.COUNTED),
    with_layouts("battleroyaleskilltable.bss", _SKILL_LAYOUTS, RowCount.COUNTED, "shadowArenaHeroes"),
    _rows(
        "battleroyalereward.bss",
        (number("ranking", "I", "rank"), item("normal_reward_item_key", "normalReward"), item("boost_reward_item_key", "boostReward")),
        ClientRange(1016, 2538),
    ),
    _rows(
        "battleroyalechangeclass.bss",
        (character("character_key", "character"), CLASS_TYPE, character("effect_character_key", "effectCharacter")),
        ClientRange(1016, 2538),
    ),
    _rows(
        "battleroyalecheeringeffectswitch.bss",
        (number("spectate_user_count", "I", "spectatorCount"), _EFFECT_SWITCHES),
        ClientRange(1379, 2538),
    ),
    _rows(
        "battleroyaletokeneffect.bss",
        (number("alert_over_point", "q", "alertOverPoint"), text("effect_file_name", "effectFile")),
        ClientRange(1547, 2538),
    ),
    _rows(
        "battleroyalgrowthstaticstatus.bss",
        (number("remain_user", "I", "remainingPlayers"), f32("dd", "addedDd"), f32("pv", "addedPv")),
        ClientRange(1036, 2538),
    ),
    ValueTable(
        "battleroyalemessageshowtime.bss",
        (number("victory_delay", "I", "victoryDelay"), number("defeat_delay", "I", "defeatDelay")),
        clients=(ClientRange(1506, 2538),),
    ),
    _rows(
        "sa_classcombo.bss",
        (CLASS_TYPE, ValueField("combo_refs", "I", text=TextRef("combos", "combos"), is_counted_list=True)),
        ClientRange(1379, 2923),
        "shadowArenaHeroes",
    ),
    _rows("sa_charactervoice.bss", _VOICE, ClientRange(1355, 2923), "shadowArenaHeroes"),
)
