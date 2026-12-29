"""The balance blocks of `gameoption.bss` as client 1784 stores them.

They hold the sheets with one value per stat, class or rate: the stat bonus
arrays between the head and the `ServantOption` run, the class arrays between
the `EtcOption` and `GuildOption` runs, and the lists between the `ItemMarket`
and `LocalizingOption` runs. Offsets are in
docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

from .runs import Run, RunField, counted


CLASS_COUNT = 32

# Indexed by the stat.
STAT_BONUSES = Run(
    "BattleStatBonus",
    (
        RunField("dd_bonus_damage", "f", "500", sheet="DDBonus"),
        RunField("dd_bonus_defence", "i", "500", sheet="DDBonus"),
        RunField("monster_dd_bonus_damage", "f", "500", sheet="MonsterDDBonus"),
        RunField("monster_dd_bonus_defence", "i", "500", sheet="MonsterDDBonus"),
        RunField("dd_bonus_from_stat_at_field", "f", "2000"),
        RunField("pv_bonus_from_stat_at_field", "f", "2000"),
        RunField("dv_bonus_from_stat_at_field", "f", "2000"),
        RunField("dd_bonus_from_stat_at_siege", "f", "2000"),
        RunField("pv_bonus_from_stat_at_siege", "f", "2000"),
        RunField("dv_bonus_from_stat_at_siege", "f", "2000"),
    ),
)

# The bonus arrays the client reads since client 2970, indexed by the displayed
# AP (DD) or DP (the others). Client Lua names the four known ones.
REBOOT_BONUSES = Run(
    "",
    (
        RunField("reboot_bonus_dd_from_stat", "f", "2000"),
        RunField("reboot_bonus_mon_dd_from_stat", "f", "2000"),
        RunField("reboot_bonus_pv_from_stat", "f", "2000"),
        RunField("unknown_5e85", "f", "2000"),
        RunField("unknown_7dc5", "f", "2000"),
        RunField("reboot_bonus_damage_resistance", "i", "2000"),
    ),
)

CLASS_BALANCE = Run(
    "ClassBalance",
    (
        RunField("class_balance", f"{CLASS_COUNT}i", str(CLASS_COUNT)),
        RunField("properties_balance", "200i", "200", sheet="PropertiesBalance"),
    ),
)

# Seven arrays of 100 i32, one per stat, indexed by the stat's point.
TRANSLATE_STAT = Run(
    "TranslateStat",
    tuple(
        RunField(name, "i", "100")
        for name in (
            "movespeed_percent",
            "attackspeed_percent",
            "castingspeed_percent",
            "critical_percent",
            "drop_item_percent",
            "fishing_percent",
            "collection_percent",
        )
    ),
)

# One value per item classify up to client 1794, then pairs of a market category and its update ticks.
LOCAL_MARKET_PRICE = Run(
    "LocalMarketPrice", (RunField("need_tick_for_update", "I", "18"), *counted("market_category_ticks", "BI")),
)


BALANCE_LISTS: tuple[Run, ...] = (
    Run("PriceRateEachExpiration", counted("price_rate_each_expiration", "ii")),
    # A list of (rate, value) pairs per difficulty 1 to 3 and enchant level: weapons 8 to 15, armor 6 to 15.
    Run(
        "ExtractBlackStone",
        (
            RunField("extract_weapon_rates", "", "24", list_fmt="ii"),
            RunField("extract_armor_rates", "", "30", list_fmt="ii"),
            RunField("extract_max_rates", "i", "3"),
        ),
    ),
    Run("TradeGameIntimacyArea", counted("trade_game_intimacy_areas", "ii")),
    Run("TradeGameDice", counted("trade_game_dice", "iii", count_fmt="Q")),
    Run("RespawnWaitTime", (RunField("respawn_wait_times", "q", "27"),)),
    # Five stats, the RGB color, four hit rates around the stun time, the drop group.
    Run("PartyMonsterStat", (RunField("party_monster_stats", "8fq4iH", "10"),)),
    Run(
        "CustomizingHairOption",
        (
            RunField("customizing_hairs", "", str(CLASS_COUNT), list_fmt="I"),
            RunField("customizing_faces", "", str(CLASS_COUNT), list_fmt="I", sheet="CustomizingFaceOption"),
            RunField("customizing_voices", "", str(CLASS_COUNT), list_fmt="I", sheet="CustomizingVoiceOption"),
            RunField("customizing_face_tattoos", "", str(CLASS_COUNT), list_fmt="I", sheet="CustomizingFaceTattoOption"),
            RunField("customizing_body_tattoos", "", str(CLASS_COUNT), list_fmt="I", sheet="CustomizingBodyTattoOption"),
            RunField("customizing_clothes", "I", str(CLASS_COUNT), sheet="CustomizingClothesOption"),
        ),
    ),
    Run("UseWpForBuff", counted("use_wp_for_buffs", "HH")),
    Run("TradeSupplyPriceRate", counted("trade_supply_price_rates", "ii")),
    # Per nation, one row per day: the day, then hours counted from the start of the week.
    Run("SiegeDayOption", counted("siege_days", "B", list_fmt="I7i")),
    Run(
        "EnchantFailCountOption",
        (
            *counted("enchant_fail_counts", "Ii"),
            RunField("min_enchant_fail_count", "i"),
            RunField("max_enchant_fail_count", "i"),
        ),
    ),
    Run(
        "EnchantFailStackOption",
        (*counted("enchant_fail_stacks_type_0", "Bi"), *counted("enchant_fail_stacks_type_1", "Bi")),
    ),
)
