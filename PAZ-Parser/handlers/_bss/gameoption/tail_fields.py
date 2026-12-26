"""The sheets after the `LocalizingOption` columns of `gameoption.bss`, as client 1784 stores them.

Each `Run` here is one stretch of columns, mostly of `EtcOption` and
`GuildOption`, with the short tables of other sheets between them. Offsets and
the evidence for each name are in docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

from .runs import Run, RunField, counted


_TERRITORY_COUNT = "9"
# The four tables of what a death costs by tendency, in file order.
_PENALTY_SHEETS = {
    "broken_socket": "BrokenSocket",
    "weaken_item": "WeakenItem",
    "item_drop": "ItemDrop",
    "exp_down": "ExpDown",
}


def _penalty_lists() -> tuple[RunField, ...]:
    """Two lists per sheet: the rows of `PenaltyIndex`, then those of `PenaltyIndexInDesert`."""
    return tuple(
        field
        for name, sheet in _PENALTY_SHEETS.items()
        for suffix in ("", "_in_desert")
        for field in counted(f"{name}_penalties{suffix}", "5i", count_fmt="Q", sheet=sheet)
    )


# Rows with an i32 and 4 bytes of padding hold whatever was in memory there.
TAIL_RUNS: tuple[Run, ...] = (
    Run("MajorSiegeTaxPercentByWeek", counted("tax_percent_by_week", "i", count_fmt="Q")),
    Run("UserChargeBuff", (RunField("user_charge_buffs", "I", "20", "buffs"),)),
    Run("PartyExperienceOption", counted("party_experience_options", "ii")),
    Run("", _penalty_lists()),
    Run("MonsterBalance", counted("monster_balances", "H8i")),
    Run("AutoLevelUp", counted("auto_level_ups", "i4xqi4x", count_fmt="Q")),
    Run(
        "GuildDuel",
        (
            *counted("target_kill_counts", "i", count_fmt="Q"),
            *counted("bettings", "i", count_fmt="Q"),
            RunField("unknown_bettings_00", "i"),
            RunField("unknown_bettings_04", "i"),
        ),
    ),
    # A character key and spawn counts; no client the layout covers has a row.
    Run("MainChannelSpawnOption", counted("main_channel_spawn_options", "Hii")),
    Run("Extraction", counted("extractions", "Bq")),
    Run(
        "ItemMarketCashItemSaleOption",
        (
            RunField("siege_valunteer_max_count", "i", sheet="EtcOption"),
            RunField("item_market_cahs_item_sale_able_count_per_user", "h"),
            RunField("item_market_cash_item_sale_able_count_reset_day_of_week", "B"),
            RunField("item_market_cash_item_sale_able_count_reset_hour", "h"),
        ),
    ),
    Run(
        "FamilyPointReward",
        (
            *counted("battle_point_rewards", "i4xq", count_fmt="Q"),
            *counted("life_point_rewards", "i4xq", count_fmt="Q"),
            *counted("etc_point_rewards", "i4xq", count_fmt="Q"),
        ),
    ),
    Run(
        "EtcOption",
        (
            RunField("special_character_level", "i"),
            RunField("special_character_skill_point", "h"),
            RunField("special_character_support_silver", "q"),
            RunField("limit_fusion_skill_level", "i"),
            RunField("notify_packet_optimize", "B"),
            *counted("auto_skill_point_ups", "qq", count_fmt="Q", sheet="AutoSkillPointUp"),
            RunField("check_member_count", "i"),
        ),
    ),
    Run("Fairy_UseItem_ByDebuff_Table", counted("fairy_debuff_items", "HI")),
    Run("Fairy_Lantern_Table", counted("fairy_lanterns", "HH")),
    Run("KnowledgePointBuff_Table", counted("knowledge_point_buffs", "iii")),
    Run("", (RunField("unknown_00", "I"), RunField("unknown_04", "qi", "unknown_00"))),
    Run(
        "DropBuffByOccupySiege",
        (
            RunField("occupy_siege_item_drop_buffs", "I", _TERRITORY_COUNT),
            RunField("occupy_siege_etc_drop_buffs", "I", _TERRITORY_COUNT),
        ),
    ),
    Run("SupportPointBonusStat", (RunField("support_point_bonus_stats", "f", "10"),)),
    Run(
        "SiegeOption",
        (
            RunField("major_siege_attack_guild_reward_minimum", "i"),
            RunField("major_siege_attack_guild_reward_maximum", "i"),
            RunField("major_siege_attack_guild_reward_rate_per_tick", "i"),
            RunField("major_siege_attack_guild_reward_tick_time", "q"),
            RunField("siege_max_resource", "q"),
            *counted("siege_keep_counts", "i"),
        ),
    ),
    Run(
        "GuildOption",
        (
            RunField("tutorial_level", "i", sheet="EtcOption"),
            RunField("guild_incentive_tax_low", "qi"),
            RunField("guild_incentive_tax_high", "qi"),
            RunField("guild_ware_house_slot_default", "B", sheet="BattleOption"),
            RunField("limit_defence_point", "f", sheet="EtcOption"),
        ),
    ),
    Run(
        "LocalizingOption",
        (
            RunField("main_link_class", "q"),
            RunField("main_link_character_exp_rate", "i"),
            RunField("main_link_character_skill_exp_rate", "i"),
            RunField("sub_link_character_level", "i"),
            RunField("sub_link_character_exp_rate", "i"),
            RunField("sub_link_character_skill_exp_rate", "i"),
        ),
    ),
    Run(
        "GuildOption",
        (
            RunField("max_volunteer_contract_amount", "q"),
            RunField("max_volunteer_contract_benefit", "q"),
            RunField("guild_vacation_return_time", "q"),
            RunField("item_auction_minimum_bid_percent", "i", sheet="EtcOption"),
            RunField("sail_folding_wind", "i", sheet="ServantOption"),
            RunField("default_item_access_level", "B", sheet="BattleOption"),
            RunField("guild_join_request_limit", "i"),
            RunField("guild_advertise_reset_seconds", "i"),
            RunField("guild_advertise_reset_time", "i"),
        ),
    ),
    Run(
        "DeliverySealRate",
        (
            RunField("fever_time_description", "i", sheet="FeverTime"),
            RunField("delivery_seal_silver_rate", "i"),
            RunField("delivery_seal_shell_rate", "i"),
            RunField("tp_item_key", "I", "", "item", sheet="EtcOption"),
        ),
    ),
    Run(
        "EtcOption",
        (
            RunField("pve_arena_limited_quest_group", "h"),
            RunField("pve_arena_limited_quest_id", "h"),
            RunField("pve_arena_can_teleport_region_key_count", "I", "", "count"),
            RunField("pve_arena_can_teleport_region_keys", "H", "pve_arena_can_teleport_region_key_count"),
            RunField("pve_arena_region_key_count", "I", "", "count"),
            RunField("pve_arena_region_keys", "H", "pve_arena_region_key_count"),
        ),
    ),
    Run(
        "BattleOption",
        (
            RunField("pvp_arena_return_position", "f", "3"),
            RunField("pvp_arena_battle_time", "Q"),
            RunField("play_ground_enter_position", "f", "3"),
            RunField("pvp_arena_champion_position", "f", "3"),
            RunField("pvp_arena_challenger_position", "f", "3"),
        ),
    ),
    Run(
        "EtcOption",
        (
            RunField("shelter_count", "B"),
            RunField("shelter_max_count", "B"),
            RunField("item_drop_increase_point_limit", "q"),
            RunField("item_drop_increase_cool_time", "q"),
            RunField("item_drop_increase_warning", "q"),
        ),
    ),
    # A life level and 15 rates by life type in the sheet; no client the layout covers has a row.
    Run("AutoLifeLevelUp", (RunField("auto_life_level_up_count", "I", "", "count"),)),
    Run(
        "HorseRace_Setting",
        (
            *counted("horse_speed_by_ranks", "f"),
            RunField("horse_race_end_time", "q"),
            RunField("horse_race_wait_time", "q"),
            RunField("horse_race_prepare_time", "q"),
            RunField("horse_race_penalty_add_time", "q"),
            RunField("horse_race_penalty_limit_time", "q"),
            *counted("horse_race_rewards", "iIq", sheet="HorseRace_Reward"),
            RunField("back_on_track_cool_time", "q"),
        ),
    ),
    Run(
        "ServantOption",
        (
            RunField("vehicle_back_transport_price", "q"),
            RunField("vehicle_back_transport_time", "q"),
        ),
    ),
    Run("CharacterGroup", counted("character_groups", "H", list_fmt="I")),
    Run(
        "EtcOption",
        (
            *counted("boss_alert_check_times", "i"),
            RunField("main_channel_set_cool_time", "i", sheet="GuildOption"),
            *counted("interaction_title_keys", "B", list_fmt="I", sheet="InteractionTitleKey"),
            *counted("awaken_guide_quests", "HH"),
            RunField("winter_mountain_start_quest_no", "HH", sheet="EtcQuestOption"),
            RunField("winter_mountain_end_quest_no", "HH", sheet="EtcQuestOption"),
        ),
    ),
    Run(
        "KillerHunt",
        (
            RunField("killer_hunt_season", "i"),
            RunField("evil_reputation_increase_time", "q"),
            RunField("max_evil_reputation", "i"),
            RunField("attack_evil_reputation", "i"),
            RunField("evil_reputation_constant", "i"),
            RunField("evil_reputation_decrease", "i"),
            RunField("reputation_increase", "i"),
            RunField("evil_reputation_decrease_cost", "i"),
            RunField("reputation_bonus_standard", "i"),
            RunField("reputation_bonus", "i"),
            RunField("max_wanted_count", "i"),
            RunField("max_wanted_cost", "q"),
            RunField("min_wanted_cost", "q"),
            RunField("reputation_increase_cool_time", "i"),
            RunField("evil_reputation_decrease_cool_time", "i"),
            RunField("declaration_cool_time", "i"),
            RunField("evil_reputation_minimum_value", "i"),
            RunField("evil_reputation_maximum_value", "i"),
        ),
    ),
    Run(
        "EtcOption",
        (
            RunField("quiz_teleport", "f", "3"),
            RunField("quiz_region", "h"),
            RunField("dealer_check_limit_distance", "i"),
            *counted("vehicle_add_stat_items", "I", kind="items", sheet="ServantOption"),
            *counted("safe_zone_clock_items", "I", kind="items", sheet="IsOnlySafeZoneClock"),
            *counted("sp_change_items", "I", kind="items", sheet="SpChangeItemList"),
            RunField("unknown_sp_change_items_00", "B"),
            RunField("fight_level_limit", "i", sheet="BattleOption"),
            RunField("dont_aggro_monster_lv_limit", "i"),
            RunField("pvp_resist_rate", "i", sheet="BattleOption"),
        ),
    ),
)
