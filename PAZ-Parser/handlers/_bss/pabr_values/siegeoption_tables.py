"""Layouts of the siege option tables the live client no longer ships.

Mercenary costs, siege object limits, territory policy points, the nation
siege and the guild team battle. Each layout's `clients` ends before the live
client. The doc of each file is `docs/file-formats/bss/<stem>_bss.md`. The
field names follow the version 1784 server datasheets.
"""

from __future__ import annotations

from dataclasses import replace

from _common.client_versions import ClientRange
from _common.rate import rate_percent
from _common.skill import skill_name
from .layout import Framing, NameLookup, RowCount, ValueField, ValueTable, without_fields
from .siege_fields import territory_key_field
from .siegeoption_names import cost_step_text, number_text, siege_object_type_text, vector_text


# siegemercenarycost_bss.md: Layout 1 has no rows and one more u32.
_MERCENARY_COST = ValueTable(
    "siegemercenarycost.bss",
    (
        ValueField("cost_index", "I", "costIndex"),
        ValueField("costs", "If", "costSteps", is_counted_list=True, display=cost_step_text),
    ),
    RowCount.COUNTED,
    count_key="costTables",
    clients=(ClientRange(1386, 2498),),
)
_SIEGE_MERCENARY_COST = replace(
    _MERCENARY_COST,
    older_layouts=(
        replace(_MERCENARY_COST, tail=(ValueField("unknown_rows_00", "I"),), clients=(ClientRange(1372, 1381),)),
    ),
)

# siegeterritorypoint_bss.md: Layout 1 ends after the count.
_TERRITORY_POINT = ValueTable(
    "siegeterritorypoint.bss",
    (
        territory_key_field("territory_key", "territory"),
        ValueField("siege_territory_policy_point", "I", "policyPoint"),
    ),
    RowCount.COUNTED,
    count_key="policyPoints",
    tail=(
        ValueField("unknown_rows", "Iqq", is_counted_list=True),
        ValueField("reduce_tax_rate", "I", "reduceTaxRate", display=rate_percent),
        ValueField("policy_possible_time", "q", "policyPossibleTime"),
        ValueField("vote_possible_time_start", "q", "votePossibleTimeStart"),
        ValueField("vote_possible_time_end", "q", "votePossibleTimeEnd"),
    ),
    clients=(ClientRange(1584, 2468),),
)
_SIEGE_TERRITORY_POINT = replace(
    _TERRITORY_POINT,
    older_layouts=(replace(_TERRITORY_POINT, tail=(), clients=(ClientRange(1579, 1579),)),),
)

_NATION_SIEGE_OPTION = ValueTable(
    "nationsiegeoptionstaticstatus.bss",
    (
        ValueField("start_hour", "i", "startHour"),
        ValueField("end_hour", "i", "endHour"),
        ValueField("start_hour_minus_1", "i"),
        ValueField("start_hour_minus_2", "i"),
        ValueField("start_day", "H", "startDay"),
        ValueField("nation_siege_add_hp", "f", "nationSiegeAddHp", display=number_text),
        ValueField("reward_tax_rate_0", "I", "rewardTaxRate0", display=rate_percent),
        ValueField("reward_tax_rate_1", "I", "rewardTaxRate1", display=rate_percent),
        ValueField("revival_point_on_dead", "I", "revivalPointOnDead"),
        ValueField("revival_cool_time_on_start", "q", "revivalCoolTimeOnStart"),
        ValueField("need_point_for_revival", "I", "needPointForRevival"),
        ValueField("max_revival_count", "I", "maxRevivalCount"),
        ValueField("revival_item_drop_key", "H", "revivalItemDropKey"),
    ),
    clients=(ClientRange(1246, 2553),),
)


def _buff_skill_field(name: str, column: str) -> ValueField:
    """A u32 skill number and the skill's name."""
    return ValueField(f"{name}_skill_no", "I", f"{column}Id", NameLookup(f"{name}_skill_name", column, skill_name))


def _vector_field(name: str, column: str | None = None) -> ValueField:
    """Three f32: a position or a box size."""
    return ValueField(name, "f", column, fixed_count=3, list_display=vector_text)


def _angle_field(name: str, column: str | None = None) -> ValueField:
    return ValueField(name, "f", column, display=number_text)


# guildteambattle_bss.md, Layout 1: a second position and angle per team,
# which newer layouts lack, so they have no column.
_TEAM_BATTLE_ALL_FIELDS: tuple[ValueField, ...] = (
    territory_key_field("territory_key", "territory"),
    _vector_field("ringout_box_pos", "ringoutBoxPos"),
    _angle_field("ringout_box_angle", "ringoutBoxAngle"),
    _vector_field("ringout_box_size", "ringoutBoxSize"),
    _vector_field("attack_team_pos_1", "attackTeamPos"),
    _vector_field("attack_team_pos_2"),
    _vector_field("defence_team_pos_1", "defenceTeamPos"),
    _vector_field("defence_team_pos_2"),
    _angle_field("attack_team_angle_1", "attackTeamAngle"),
    _angle_field("attack_team_angle_2"),
    _angle_field("defence_team_angle_1", "defenceTeamAngle"),
    _angle_field("defence_team_angle_2"),
)
# Layouts 2 and 3, the same rows without and with the PABR parts.
_TEAM_BATTLE_ONE_POSITION = without_fields(
    _TEAM_BATTLE_ALL_FIELDS,
    "attack_team_pos_2",
    "defence_team_pos_2",
    "attack_team_angle_2",
    "defence_team_angle_2",
)
_TEAM_BATTLE = ValueTable(
    "guildteambattle.bss",
    (
        *_TEAM_BATTLE_ONE_POSITION,
        _vector_field("attack_team_door_pos", "attackTeamDoorPos"),
        _vector_field("defence_team_door_pos", "defenceTeamDoorPos"),
    ),
    RowCount.COUNTED,
    count_key="teamBattleTerritories",
    head=(
        _buff_skill_field("attack_win_buff", "attackWinBuff"),
        _buff_skill_field("attack_no_battle_win_buff", "attackNoBattleWinBuff"),
        _buff_skill_field("defence_win_buff", "defenceWinBuff"),
        ValueField("ringout_time", "q", "ringoutTime"),
    ),
    clients=(ClientRange(822, 2560),),
)
_GUILD_TEAM_BATTLE = replace(
    _TEAM_BATTLE,
    older_layouts=(
        replace(_TEAM_BATTLE, fields=_TEAM_BATTLE_ONE_POSITION, clients=(ClientRange(805, 814),)),
        replace(
            _TEAM_BATTLE,
            fields=_TEAM_BATTLE_ONE_POSITION,
            framing=Framing.BARE,
            clients=(ClientRange(771, 794),),
        ),
        replace(
            _TEAM_BATTLE,
            fields=_TEAM_BATTLE_ALL_FIELDS,
            framing=Framing.BARE,
            clients=(ClientRange(760, 760),),
        ),
    ),
)


SIEGE_OPTION_TABLES: tuple[ValueTable, ...] = (
    _SIEGE_MERCENARY_COST,
    # One u8 per siege object type up to the string table.
    ValueTable(
        "siegeobjectmaxcount.bss",
        (ValueField("max_count", "B", "maxCount"),),
        RowCount.TO_TABLE_START,
        count_key="siegeObjectTypes",
        index_column="siegeObjectType",
        index_display=siege_object_type_text,
        clients=(ClientRange(1519, 3293),),
    ),
    _SIEGE_TERRITORY_POINT,
    _NATION_SIEGE_OPTION,
    _GUILD_TEAM_BATTLE,
)
