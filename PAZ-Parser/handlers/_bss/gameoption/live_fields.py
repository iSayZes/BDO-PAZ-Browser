"""The option runs of the live client, from those of client 1784.

The runs after the last `LocalizingOption` column are in `live_tail_fields.py`.
Offsets are in docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

from .balance_fields import BALANCE_LISTS
from .localizing_fields import CLASS_OPTIONS, RATE_OPTIONS, REGION_OPTIONS, SERVICE_OPTIONS
from .live_tail_fields import LIVE_TAIL_RUNS
from .run_edits import Runs, before, changed, without, without_span
from .run_fields import BODY_RUNS
from .runs import RunField


_CLASS_COUNT = "47"
_CLASS_FIELDS = ("hairs", "faces", "voices", "face_tattoos", "body_tattoos", "clothes")


def _live_balance_lists() -> Runs:
    runs = without(
        BALANCE_LISTS, "extract_weapon_rates", "extract_armor_rates", "extract_max_rates", "party_monster_stats",
    )
    runs = changed(runs, "respawn_wait_times", count="33")
    for name in _CLASS_FIELDS:
        runs = changed(runs, f"customizing_{name}", count=_CLASS_COUNT)
    return changed(runs, "siege_days", list_fmt="I8i")


def _live_region_options() -> Runs:
    runs = without(
        (REGION_OPTIONS,),
        "bonus_dd_type",
        "price_balance_level",
        "monster_balance_level",
        "character_remove_except_world_no",
        "check_unique_name",
        "first_connect",
    )
    runs = before(runs, "character_remove_except_date_ref", RunField("unknown_accessible_region_group_keys_43", "10s"))
    runs = before(runs, "base_price_correction_value_for_cash_item", RunField("unknown_accessible_region_group_keys_59", "5s"))
    runs = before(runs, "death_penalty_type", RunField("unknown_accessible_region_group_keys_7f", "B", "3"))
    runs = without(runs, "death_penalty_type")
    runs = without_span(runs, "installable_siege_tent_count", "cpu_busy_rate")
    runs = before(runs, "channel_move_only_safety_area", RunField("unknown_accessible_region_group_keys_bc", "90s"))
    for first, last in (
        ("adventure_start_date_ref", "adventure_reward_items"),
        ("localwar_kill_buff", "localwar_start_min_count"),
        ("local_war_limited_level", "local_war_loser_rewards"),
    ):
        runs = without_span(runs, first, last)
    return before(runs, "family_point", RunField("unknown_personal_battle_loser_rewards_18", "q"))


def _live_service_options() -> Runs:
    runs = without(
        (SERVICE_OPTIONS,),
        "limited_ap_type",
        "use_pearl_per_stamp_standard",
        "guild_quest_balance",
        "shadow_arena_season",
        "major_siege_add_hp_decrease",
        "need_item_for_individual_copy",
    )
    runs = without_span(runs, "minor_siege_respawn_wait_min_time", "major_siege_respawn_wait_max_time")
    runs = without_span(runs, "quest_for_copy", "caphras_price_for_copy")
    runs = before(runs, "tier_by_stat", RunField("unknown_possible_special_character_classes_27", "q", "8"))
    runs = before(runs, "growth_equip_rate", RunField("unknown_pet_only_one_28", "i"), RunField("unknown_pet_only_one_2c", "i"))
    return before(runs, "sha_free_season", RunField("unknown_box_openable_gold_keys_35", "i"))


def _live_class_options() -> Runs:
    name = "unknown_cash_item_weight_keys"
    runs = before(
        (CLASS_OPTIONS,),
        "possible_class_ref",
        RunField("arena_season", "B"),
        RunField("item_probability_max_groups", "i", "2"),
        RunField("artifact_inventory_count", "i"),
        RunField("artifact_set_count", "i"),
        RunField(f"{name}_11", "B"),
        RunField("later_web_link_pattern_refs", "I", "4", "strings", sheet="-"),
        RunField(f"{name}_22", "H", "2"),
        RunField(f"{name}_26", "I"),
        RunField(f"{name}_2a", "iqqq", f"{name}_26"),
        RunField(f"{name}_2a_00", "I"),
        RunField(f"{name}_2a_04", "I"),
    )
    for kind in ("", "collect_", "fishing_"):
        runs = changed(runs, f"{kind}drop_event_main_group_key", fmt="I")
    return runs


# The record of client 3561 from the head's end to the string table.
LIVE_RUNS_3561: Runs = (
    *BODY_RUNS,
    *_live_balance_lists(),
    RATE_OPTIONS,
    *_live_region_options(),
    *_live_service_options(),
    *_live_class_options(),
    *LIVE_TAIL_RUNS,
)


def without_fantasy_need_item(runs: Runs) -> Runs:
    """`runs` of client 3561 as client 3569 stores them.

    The item of the Mythical horse exchange moved to `servantfantasymix.bss`,
    and the highest success rate is gone.
    """
    return without(
        runs, "fantasy_upgrade_need_item_key", "fantasy_upgrade_item_max_count", "fantasy_upgrade_max_success_rate",
    )


# The live record from the head's end to the string table.
LIVE_RUNS: Runs = without_fantasy_need_item(LIVE_RUNS_3561)
