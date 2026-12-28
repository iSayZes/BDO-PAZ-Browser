"""The runs after the `LocalizingOption` columns on clients 3464 and later, from those of client 1784.

They end at the string table. The columns client 1784 does not have are named
from the option sheets of client 2052 and from client Lua, see Field Names in
docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

from .run_edits import Runs, before, changed, without, without_span
from .runs import Run, RunField, counted
from .tail_fields import TAIL_RUNS


_TERRITORY_COUNT = "14"
_USER_CHARGE_TYPE_COUNT = "26"


def _penalties_to_family_points(runs: Runs) -> Runs:
    runs = without(runs, "monster_balances_count", "monster_balances", "siege_valunteer_max_count")
    runs = without_span(runs, "item_drop_penalties_count", "item_drop_penalties_in_desert")
    runs = changed(runs, "user_charge_buffs", count=_USER_CHARGE_TYPE_COUNT)
    return changed(runs, "extractions", fmt="BBq")


def _special_character_to_siege(runs: Runs) -> Runs:
    runs = before(runs, "special_character_level", RunField("max_family_point_reward_money", "q"))
    runs = changed(runs, "fairy_debuff_items", fmt="II")
    runs = changed(runs, "fairy_lanterns", fmt="IH")
    runs = changed(runs, "occupy_siege_item_drop_buffs", count=_TERRITORY_COUNT)
    runs = changed(runs, "occupy_siege_etc_drop_buffs", count=_TERRITORY_COUNT)
    runs = before(
        runs,
        "major_siege_attack_guild_reward_minimum",
        RunField("unknown_04_70", "", _TERRITORY_COUNT, list_fmt="H", list_count_fmt="Q"),
    )
    runs = without(
        runs,
        "support_point_bonus_stats",
        "guild_vacation_return_time",
        "delivery_seal_silver_rate",
        "delivery_seal_shell_rate",
        "tp_item_key",
    )
    name = "unknown_siege_keep_counts"
    runs = before(
        runs,
        "default_item_access_level",
        *(RunField(f"{name}_{offset}", "i") for offset in ("55", "59", "5d", "61", "65")),
        RunField(f"{name}_69", "q"),
    )
    return before(
        runs, "pve_arena_limited_quest_group", RunField(f"{name}_82", "i"), RunField(f"{name}_86", "i"),
    )


def _characters_to_item_lists(runs: Runs) -> Runs:
    runs = changed(runs, "character_groups", fmt="I")
    runs = before(runs, "interaction_title_keys_count", RunField("unknown_boss_alert_check_times_04", "q"))
    runs = without_span(runs, "killer_hunt_season", "evil_reputation_maximum_value")
    return without(runs, "dealer_check_limit_distance")


# What clients after 1784 added behind the last column of client 1784.
_RECORD_END = Run(
    "EtcOption",
    (
        RunField("agris_field_max_times", "q", "2"),
        RunField("marny_wave_condition", "HH"),
        RunField("hadum_field_enter_action_delay", "h"),
        RunField("exchange_light_stone_item_key", "I", "", "item"),
        RunField("purify_light_stone_item_keys", "II", "4"),
        RunField("unknown_3a", "q"),
        RunField("unknown_42", "q"),
        RunField("unknown_4a", "B", "3"),
        RunField("unknown_4d", "H", "11"),
        RunField("unknown_63", "B"),
        RunField("unknown_64", "i"),
        RunField("unknown_68", "I"),
        RunField("unknown_6c", "HH", "unknown_68"),
        RunField("unknown_6c_00", "i", "7"),
        RunField("unknown_6c_1c", "I"),
        RunField("unknown_6c_20", "q", "3"),
        RunField("unknown_6c_38", "i"),
        RunField("unknown_6c_3c", "q"),
        RunField("unknown_6c_44", "I"),
        RunField("unknown_6c_48", "BI", "unknown_6c_44"),
        RunField("unknown_6c_48_00", "I"),
        RunField("unknown_6c_48_04", "BI", "unknown_6c_48_00"),
        RunField("unknown_6c_48_04_00", "I"),
        RunField("unknown_6c_48_04_04", "H"),
        RunField("unknown_6c_48_04_06", "i", "2"),
        RunField("unknown_6c_48_04_0e", "B"),
        RunField("unknown_6c_48_04_0f", "i", "2"),
        RunField("unknown_6c_48_04_17", "q", "2"),
        RunField("unknown_6c_48_04_27", "f"),
        RunField("unknown_6c_48_04_2b", "i"),
        RunField("unknown_6c_48_04_2f", "q"),
        RunField("unknown_6c_48_04_37", "i"),
        RunField("unknown_6c_48_04_3b", "f", "3"),
    ),
)

LIVE_TAIL_RUNS: Runs = (
    *_characters_to_item_lists(_special_character_to_siege(_penalties_to_family_points(TAIL_RUNS))),
    _RECORD_END,
)


def tail_before_3561(runs: Runs) -> Runs:
    """`runs` of client 3561 as clients 3464 to 3537 store them: u16 character keys, and two fields less."""
    runs = changed(runs, "fairy_lanterns", fmt="HH")
    runs = changed(runs, "character_groups", fmt="H")
    return without(runs, "unknown_siege_keep_counts_86", "unknown_6c_48_04_2f")


def with_exception_ways(runs: Runs) -> Runs:
    """`runs` with the region keys of the `ExceptionWay` sheet, which left the record with client 3537."""
    return before(
        runs, "hadum_field_enter_action_delay", *counted("exception_way_region_keys", "H", sheet="ExceptionWay"),
    )
