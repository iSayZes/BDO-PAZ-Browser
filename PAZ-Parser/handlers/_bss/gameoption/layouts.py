"""The `gameoption.bss` layouts: the head and the option runs of each client range.

Layouts 1 to 18 (clients 1685 to 1980) and 23 to 26 (clients 3464 and later)
read the whole record. They derive from the runs of client 1784, Layout 8.
Layouts 19 to 22 stop after the `MovementVerifyOption` run, as the doc does.
Full layouts in docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

from dataclasses import dataclass

from _common.client_versions import ClientRange
from .balance_fields import (
    BALANCE_LISTS,
    CLASS_BALANCE,
    LOCAL_MARKET_PRICE,
    REBOOT_BONUSES,
    STAT_BONUSES,
    TRANSLATE_STAT,
)
from .head_fields import HEAD
from .live_fields import LIVE_RUNS, LIVE_RUNS_3561, without_fantasy_need_item
from .live_tail_fields import tail_before_3561, with_exception_ways
from .localizing_fields import CLASS_OPTIONS, CONTENTS_GROUPS, RATE_OPTIONS, REGION_OPTIONS, SERVICE_OPTIONS
from .run_edits import Runs, before, changed, without
from .run_fields import (
    BODY_RUNS,
    ETC_OPTION,
    GUILD_OPTION,
    ITEM_MARKET,
    MOVEMENT_VERIFY_OPTION,
    SERVANT_OPTION,
)
from .runs import Run, RunField, counted
from .tail_fields import TAIL_RUNS


@dataclass(frozen=True)
class GameOptionLayout:
    """One record shape. `number` is its Layout N in the doc."""

    number: int
    head: Run
    runs: Runs
    # Test clients whose file this layout reads up to the end of `runs`. They
    # only order the tries (`client_versions.py`). Empty for a short read that
    # is tried after every other layout.
    clients: tuple[ClientRange, ...]
    # True when the runs end at the string table. A read that stops elsewhere is refused.
    is_whole: bool = False


# The heads, newest first. Each starts from the next newer one.
_HEAD_21 = before((HEAD,), "max_decreasable_hp_by_damage_rate_module", RunField("percent_damage_pv_rate", "i"))
_ATTACK_RATES = (
    RunField("back_attack_damage_rate", "i"),
    RunField("counter_attack_damage_rate", "i"),
    RunField("down_attack_damage_rate", "i"),
    RunField("air_attack_damage_rate", "i"),
    RunField("speed_attack_damage_rate", "i"),
    RunField("action_restriction_remain_tick", "q"),
)
_HEAD_20 = before(without(_HEAD_21, "unknown_04", "unknown_32"), "inn_rental_time", *_ATTACK_RATES)
_HEAD_20 = before(_HEAD_20, "summon_monster_count_limit", *counted("decrease_drop_rates", "I", count_fmt="Q"))
_HEAD_20 = before(_HEAD_20, "monster_power_in_night", RunField("max_local_war_player", "i"))
_HEAD_20 = before(_HEAD_20, "expired_tent_check_day", RunField("super_skill_base_rate", "i"))
_HEAD_19 = before(_HEAD_20, "pvp_class_balance_rate", RunField("siege_bonus_damage_rate", "i"))
_HEAD_1 = without(_HEAD_19, "unknown_98")

_SERVANT_OPTION_20 = before(
    (SERVANT_OPTION,), "elephant_taming_item_key", RunField("taming_item_key", "I", "", "item"),
)
_SERVANT_OPTION_1 = without(_SERVANT_OPTION_20, "unknown_revive_costs_08")
_GUILD_OPTION_1 = without((GUILD_OPTION,), "unknown_king_or_lord_tent_attack_percents_28")


def _etc_option_1() -> Runs:
    """The first `EtcOption` run up to client 1980."""
    runs = without(
        (ETC_OPTION,),
        *(f"unknown_working_trash_exchange_keys_{offset}" for offset in ("2e", "32", "bc", "c0")),
        "tent_slope_limit",
    )
    # The character key grew to a u32 with client 3561, the two collect keys some time after 1980.
    for name in ("desert_storm_shielder_character_keys", "pruning", "catchbug"):
        runs = changed(runs, name, fmt="H")
    added: dict[str, tuple[RunField, ...]] = {
        "is_check_for_operation": (RunField("territory_trade_authority_auction_sale_time", "Q"),),
        "world_chat_condition": (
            RunField("normal_trade_drop_rate", "i"),
            RunField("smuggling_trade_drop_rate", "i"),
            RunField("territory_trade_drop_rate", "i"),
            RunField("territory_trade_authority_bidder_count", "h"),
        ),
        "prevent_downgrade_item_key": (
            RunField("localwar_item_rate", "i"),
            RunField("localwar_item_key", "I", "", "item"),
            RunField("horserace_item_key", "I", "", "item"),
        ),
        "desert_storm_shielder_character_key_count": (
            RunField("user_chat_block_with_item", "I", "", "item"),
        ),
        "comeback_standard_time": (
            RunField("defence_pose_decrease_guard_rate", "i"),
            RunField("defence_pose_decrease_damage_rate", "i"),
            RunField("balance_channel_decrease_damage_rate", "i"),
        ),
    }
    for name, new_fields in added.items():
        runs = before(runs, name, *new_fields)
    return runs


# Client 1784 up to the ItemMarket run, which clients 1474 to 1680 share.
_FIRST_RUNS_8: Runs = (
    STAT_BONUSES,
    *_SERVANT_OPTION_1,
    MOVEMENT_VERIFY_OPTION,
    *_etc_option_1(),
    CLASS_BALANCE,
    TRANSLATE_STAT,
    *_GUILD_OPTION_1,
    LOCAL_MARKET_PRICE,
    ITEM_MARKET,
)
_RUNS_8: Runs = (
    *_FIRST_RUNS_8,
    *BALANCE_LISTS,
    RATE_OPTIONS,
    REGION_OPTIONS,
    CONTENTS_GROUPS,
    SERVICE_OPTIONS,
    CLASS_OPTIONS,
    *TAIL_RUNS,
)

# Older than client 1784, each from the next newer one.
_RUNS_7 = without(_RUNS_8, "winter_mountain_start_quest_no", "winter_mountain_end_quest_no")
_RUNS_6 = without(_RUNS_7, "cash_item_weight_keys_count", "cash_item_weight_keys")
_RUNS_5 = without(_RUNS_6, "pvp_resist_rate")
_RUNS_4 = without(_RUNS_5, "otp_add_attack", "otp_add_defense")
_RUNS_3 = without(_RUNS_4, "dont_aggro_monster_lv_limit")
_RUNS_2 = without(_RUNS_3, "fight_level_limit")
_RUNS_1 = changed(
    without(_RUNS_2, "main_and_arousal_rates_count", "main_and_arousal_rates"), "character_groups", list_fmt="B",
)

# Newer than client 1784, each from the next older one. The `_END` fields follow the last run.
_END_9 = (RunField("moon_stone_item_key", "I", "", "item"),)
_END_12 = (*_END_9, RunField("agris_field_max_times", "q", "2"))
_END_15 = (*_END_12, RunField("marny_wave_condition", "HH"))
_END_17 = (*_END_15, *counted("exception_way_region_keys", "H", sheet="ExceptionWay"))
_BODY_9 = _RUNS_8
_BODY_10 = without(_BODY_9, "need_tick_for_update")
_BODY_10 = changed(_BODY_10, "occupy_siege_item_drop_buffs", count="10")
_BODY_10 = changed(_BODY_10, "occupy_siege_etc_drop_buffs", count="10")
_BODY_11 = before(_BODY_10, "possible_class_ref", RunField("arena_season", "B"))
_BODY_13 = before(
    _BODY_11,
    "possible_class_ref",
    RunField("artifact_inventory_count", "i"),
    RunField("artifact_set_count", "i"),
)
_BODY_14 = before(_BODY_13, "artifact_inventory_count", RunField("item_probability_max_groups", "i", "2"))
_BODY_16 = before(_BODY_14, "special_character_level", RunField("max_family_point_reward_money", "q"))
_BODY_18 = before(_BODY_16, "possible_class_ref", RunField("unknown_after_cash_item_weight_keys", "I"))

_LIVE_RUNS_24 = changed(tail_before_3561(LIVE_RUNS_3561), "desert_storm_shielder_character_keys", fmt="H")
_LIVE_RUNS_23 = with_exception_ways(_LIVE_RUNS_24)
_SHORT_RUNS_24 = changed(BODY_RUNS, "desert_storm_shielder_character_keys", fmt="H")
_VERIFIED_RUNS = (SERVANT_OPTION, MOVEMENT_VERIFY_OPTION)
_VERIFIED_RUNS_20 = (STAT_BONUSES, *_SERVANT_OPTION_20, MOVEMENT_VERIFY_OPTION)


def _live(number: int, runs: Runs, first: int, last: int | None) -> GameOptionLayout:
    """A layout of the live head whose runs reach the string table."""
    return GameOptionLayout(number, HEAD, runs, (ClientRange(first, last),), is_whole=True)


def _whole(number: int, runs: Runs, first: int, last: int, end: tuple[RunField, ...] = ()) -> GameOptionLayout:
    """A layout of the 1784 head whose runs, with the `end` fields after them, reach the string table."""
    all_runs = (*runs, Run("EtcOption", end)) if end else runs
    return GameOptionLayout(number, _HEAD_1[0], all_runs, (ClientRange(first, last),), is_whole=True)


# Newest first. The four entries without a client are what is left when a
# patch moves a field past the ItemMarket run.
LAYOUTS: tuple[GameOptionLayout, ...] = (
    _live(26, LIVE_RUNS, 3569, None),
    _live(25, LIVE_RUNS_3561, 3561, 3561),
    _live(24, _LIVE_RUNS_24, 3537, 3537),
    _live(23, _LIVE_RUNS_23, 3464, 3483),
    GameOptionLayout(22, HEAD, (REBOOT_BONUSES, *_VERIFIED_RUNS), (ClientRange(3037, 3454),)),
    GameOptionLayout(21, _HEAD_21[0], (STAT_BONUSES, REBOOT_BONUSES, *_VERIFIED_RUNS), (ClientRange(2978, 3021),)),
    GameOptionLayout(20, _HEAD_20[0], _VERIFIED_RUNS_20, (ClientRange(2567, 2794),)),
    GameOptionLayout(19, _HEAD_19[0], _VERIFIED_RUNS_20, (ClientRange(2384, 2560),)),
    _whole(18, _BODY_18, 1980, 1980, _END_17),
    _whole(17, _BODY_16, 1958, 1969, _END_17),
    _whole(16, _BODY_16, 1950, 1950, _END_15),
    _whole(15, _BODY_14, 1945, 1945, _END_15),
    _whole(14, _BODY_14, 1908, 1937, _END_12),
    _whole(13, _BODY_13, 1881, 1897, _END_12),
    _whole(12, _BODY_11, 1854, 1871, _END_12),
    _whole(11, _BODY_11, 1826, 1846, _END_9),
    _whole(10, _BODY_10, 1804, 1822, _END_9),
    _whole(9, _BODY_9, 1794, 1794, _END_9),
    _whole(8, _RUNS_8, 1784, 1790),
    _whole(7, _RUNS_7, 1774, 1774),
    _whole(6, _RUNS_6, 1759, 1771),
    _whole(5, _RUNS_5, 1754, 1754),
    _whole(4, _RUNS_4, 1749, 1749),
    _whole(3, _RUNS_3, 1717, 1743),
    _whole(2, _RUNS_2, 1710, 1710),
    _whole(1, _RUNS_1, 1685, 1704),
    GameOptionLayout(1, _HEAD_1[0], _FIRST_RUNS_8, (ClientRange(1474, 1680),)),
    GameOptionLayout(10, _HEAD_1[0], without(_FIRST_RUNS_8, "need_tick_for_update"), ()),
    GameOptionLayout(26, HEAD, without_fantasy_need_item(BODY_RUNS), ()),
    GameOptionLayout(25, HEAD, BODY_RUNS, ()),
    GameOptionLayout(24, HEAD, _SHORT_RUNS_24, ()),
)
