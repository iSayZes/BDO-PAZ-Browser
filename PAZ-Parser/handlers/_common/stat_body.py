"""The stat body: the character stats from HP to the AP and DP bonus.

`experience.bss` level records, `hardcorecharacterstatstaticstatus.bss` rows
and `servantexperience.dbss` records hold it with the same fields in the same
order. The Character Fields of `characterstatic.dbss` hold it too, whose
parser reads only `max_hp` from it. The names follow the `Pc_Table` and
`Servant_Table` sheet columns the client loads into each slot. Layout in
docs/file-formats/bss/experience_bss.md, Stat Body.

The body changed with the client, in the same steps in every file:

    client   change
    1036     injury_hp_regen added
    1064     ap_bonus and dp_bonus added
    2919     stun_gauge removed
    3030     damage_resistance removed
    3326     4 zero bytes added after dp_bonus
    3561     8 zero bytes added after varied_speed_rate and after max_varied_speed
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from functools import cached_property

from _common.binary import whole_float
from _common.record_reader import RecordReader

# (field, struct code, count). A field of None is a run of zero bytes.
_Field = tuple[str | None, str, int]


@dataclass(frozen=True)
class StatBody:
    """The stat body of one span of clients."""

    fields: tuple[_Field, ...]

    @cached_property
    def format(self) -> struct.Struct:
        return struct.Struct("<" + "".join(f"{count}{code}" for _, code, count in self.fields))

    def read(self, reader: RecordReader) -> dict:
        """The fields of the body `reader` is at, None for a field this body does not have.

        A field of several values is a list. Raises ValueError when the body runs past the record.
        """
        values = iter(reader.unpack(self.format))
        record: dict = dict.fromkeys(STAT_FIELDS)
        for name, code, count in self.fields:
            if name is None:
                continue
            read = [next(values) for _ in range(count)]
            if code == "f":
                read = [whole_float(value) for value in read]
            record[name] = read if count > 1 else read[0]
        return record


def _stat_body(
    *,
    has_injury_hp_regen: bool = True,
    has_bonuses: bool = True,
    has_stun_gauge: bool = False,
    has_damage_resistance: bool = False,
    tail_zeros: int = 0,
    speed_zeros: int = 0,
) -> StatBody:
    fields: tuple[_Field, ...] = (
        ("max_hp", "f", 1),
        ("max_mp", "i", 1),
        ("stun_gauge", "h", int(has_stun_gauge)),
        # One per sub resource kind.
        ("sub_resource_point", "i", 5),
        ("hp_regen", "f", 1),
        ("mp_regen", "i", 1),
        ("ap_regen", "i", 1),
        ("regen_sub_resource_point", "i", 1),
        ("active_regen_sub_resource_point", "i", 1),
        ("critical_rate", "i", 1),
        ("max_critical_rate", "i", 1),
        ("max_drop_item_luck", "i", 1),
        ("max_fishing_luck", "i", 1),
        ("max_collection_luck", "i", 1),
        ("max_weight", "q", 1),
        ("production_hit", "f", 1),
        ("suspension", "i", 1),
        # Direct, ranged, magic.
        ("damage_resistance", "i", 3 * has_damage_resistance),
        # Attack, movement, casting.
        ("varied_speed_rate", "i", 3),
        (None, "x", speed_zeros),
        ("max_varied_speed", "i", 3),
        (None, "x", speed_zeros),
        ("injury_hp_regen", "f", int(has_injury_hp_regen)),
        ("ap_bonus", "f", int(has_bonuses)),
        ("dp_bonus", "f", int(has_bonuses)),
        (None, "x", tail_zeros),
    )
    return StatBody(tuple(field for field in fields if field[2]))


# Each named by the first client that has it.
STAT_BODY_814 = _stat_body(
    has_stun_gauge=True, has_damage_resistance=True, has_injury_hp_regen=False, has_bonuses=False
)
STAT_BODY_1036 = _stat_body(has_stun_gauge=True, has_damage_resistance=True, has_bonuses=False)
STAT_BODY_1064 = _stat_body(has_stun_gauge=True, has_damage_resistance=True)
STAT_BODY_2919 = _stat_body(has_damage_resistance=True)
STAT_BODY_3030 = _stat_body()
STAT_BODY_3326 = _stat_body(tail_zeros=4)
STAT_BODY_3561 = _stat_body(tail_zeros=4, speed_zeros=8)

# Every field any client has, in body order.
STAT_FIELDS: tuple[str, ...] = tuple(name for name, _, _ in STAT_BODY_1064.fields if name is not None)
