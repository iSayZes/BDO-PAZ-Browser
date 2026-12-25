"""The head fields of the live `gameoption.bss`, the first columns of the `BattleOption` loader.

`layouts.py` derives the heads of older clients from this list. Offsets and
the evidence for each name are in docs/file-formats/bss/gameoption_bss.md.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class HeadField:
    """One head field: doc field name and `struct` format. An `s` format is a byte run nobody understands."""

    name: str
    fmt: str

    @property
    def is_unknown(self) -> bool:
        return self.name.startswith("unknown_")


HEAD_FIELDS: tuple[HeadField, ...] = (
    HeadField("unknown_04", "36s"),
    HeadField("inn_rental_time", "q"),
    HeadField("inn_room_service_time", "h"),
    HeadField("unknown_32", "10s"),
    HeadField("summon_monster_count_limit", "I"),
    HeadField("max_decreasable_hp_by_damage_rate_module", "f"),
    HeadField("max_decreasable_mp_by_damage_rate_module", "i"),
    HeadField("unknown_48", "13s"),
    HeadField("saving_buff_time", "Q"),
    HeadField("saving_cool_time", "Q"),
    HeadField("unknown_65", "24s"),
    HeadField("authentic_password_limit", "B"),
    HeadField("password_length_min", "B"),
    HeadField("password_length_max", "B"),
    HeadField("revival_product_no", "I"),
    HeadField("rescue_cool_time", "Q"),
    HeadField("final_level_up_condition_ref", "I"),
    HeadField("mail_remain_time", "Q"),
    HeadField("unknown_98", "Q"),
    HeadField("reset_awakening_need_exp", "q"),
    HeadField("expired_tent_check_day", "B"),
    HeadField("unknown_a9", "20s"),
    HeadField("attack_to_servant_rate", "i"),
    HeadField("re_awakening_item_key", "I"),
)
