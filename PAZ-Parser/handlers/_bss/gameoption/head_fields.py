"""The head of the live `gameoption.bss`: the first columns of the `BattleOption` sheet.

`layouts.py` derives the heads of older clients from this list. Offsets and
the evidence for each name are in docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

from .runs import Run, RunField


HEAD = Run(
    "BattleOption",
    (
        RunField("unknown_04", "36s"),
        RunField("inn_rental_time", "q"),
        RunField("inn_room_service_time", "h"),
        RunField("unknown_32", "10s"),
        RunField("summon_monster_count_limit", "I"),
        RunField("max_decreasable_hp_by_damage_rate_module", "f"),
        RunField("max_decreasable_mp_by_damage_rate_module", "i"),
        RunField("monster_power_in_night", "i"),
        RunField("monster_experience_in_night", "i"),
        RunField("monster_drop_rate_in_night", "i"),
        RunField("use_channel_instance", "B"),
        RunField("saving_buff_time", "Q"),
        RunField("saving_cool_time", "Q"),
        RunField("trade_summary_interval", "q"),
        RunField("collect_spawn_percent_in_server_beginning", "i"),
        RunField("collect_awake_delay", "q"),
        RunField("collect_spawn_percent_for_delay", "i"),
        RunField("authentic_password_limit", "B"),
        RunField("password_length_min", "B"),
        RunField("password_length_max", "B"),
        RunField("revival_product_no", "I"),
        RunField("rescue_cool_time", "Q"),
        RunField("final_level_up_condition_ref", "I", "", "string"),
        RunField("mail_remain_time", "Q"),
        RunField("unknown_98", "Q"),
        RunField("reset_awakening_need_exp", "q"),
        RunField("expired_tent_check_day", "B"),
        RunField("random_pv_rate", "i"),
        RunField("pvp_pv_rate", "i"),
        RunField("pvp_dv_rate_for_test_server", "i"),
        RunField("pvp_class_balance_rate", "i"),
        RunField("random_add_damage_rate", "i"),
        RunField("attack_to_servant_rate", "i"),
        RunField("re_awakening_item_key", "I", "", "item"),
    ),
)
