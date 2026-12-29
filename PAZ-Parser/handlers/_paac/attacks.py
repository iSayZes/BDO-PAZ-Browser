"""The attacks of an action, decoded from the blocks of its attack frame events.

Offsets are those of the Attack Parameters, Attack Arrow Parameters and Attack
Skill Parameters in docs/file-formats/other/actionchart_paac.md. A block of
another size, as on clients older than the tables, gives no values. Angles are
in degrees and rates in percent here. The file has radians and 1/10,000 of a
percent.
"""

from __future__ import annotations

import math
import struct
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass

# The sized blocks of one attack event, in file order.
AttackBlocks = tuple[bytes, ...]
AttackValue = int | float | str | None

_RATE_UNITS_PER_PERCENT = 10_000
_UNUSED_BUFF_SLOT = 0xFF
_ANGLE_DIGITS = 2
_ANGLES = frozenset({"attack_angle", "attack_push_angle", "attack_turn_angle", "attack_bomb_angle"})
_RATES = frozenset({"attack_damage_division_min_rate", "attack_damage_division_dec_rate"})


@dataclass(frozen=True)
class BlockTable:
    """The named fields of one block shape, as (field, struct format, offset)."""

    fields: tuple[tuple[str, str, int], ...]


def _attack_table(hand_type: int, *, has_stun_gauge: bool) -> BlockTable:
    """The Attack Parameters. `hand_type` is the offset the two newest shapes differ from."""
    stun_gauge = (("attack_stun_gauge", "H", 0xCC),) if has_stun_gauge else ()
    return BlockTable((
        ("attack_target_type", "I", 0x00),
        ("attack_length", "H", 0xB0),
        ("attack_length_min", "H", 0xB4),
        ("attack_angle", "f", 0x08),
        ("attack_field", "3f", 0x10),
        ("attack_position_type", "B", hand_type + 0x01),
        ("attack_position_x", "h", 0xB8),
        ("attack_position_z", "h", 0xBA),
        ("attack_bomb_length", "H", 0xB2),
        ("attack_bomb_angle", "f", 0x40),
        ("attack_bomb_height", "f", 0xAC),
        ("attack_push_distance", "f", 0x1C),
        ("attack_push_angle", "f", 0x2C),
        ("attack_push_direction_type", "B", 0x30),
        ("attack_turn_angle", "f", 0x34),
        ("attack_damage_division_type", "B", 0x4C),
        ("attack_damage_division_min_rate", "i", 0x44),
        ("attack_damage_division_dec_rate", "i", 0x48),
        *stun_gauge,
        ("attack_weapon_hand_type", "B", hand_type),
        ("attack_max_targets", "B", hand_type + 0x05),
        ("attack_max_targets_non_player", "B", hand_type + 0x06),
    ))


def _skill_table(pvp_slots: int) -> BlockTable:
    return BlockTable((
        ("attack_skill_no", "H", 0x06),
        ("attack_throw_position", "3h", 0x00),
        ("attack_buff_list", "11B", 0x0A),
        ("attack_buff_list_for_player", "11B", 0x15),
        ("attack_buff_list_pve", f"{pvp_slots}B", 0x20),
        ("attack_buff_list_pvp", f"{pvp_slots}B", 0x20 + pvp_slots),
    ))


_ARROW_TABLE = BlockTable((
    ("attack_arrow_height", "f", 0x00),
    ("attack_arrow_move_distance", "f", 0x08),
    ("attack_arrow_radius", "f", 0x0C),
    ("attack_arrow_acc", "f", 0x10),
))

# No two kinds of block share a size, so the size alone names the table.
_TABLES: Mapping[int, BlockTable] = {
    222: _attack_table(0xD2, has_stun_gauge=True),
    220: _attack_table(0xD0, has_stun_gauge=False),
    218: _ARROW_TABLE,
    216: _ARROW_TABLE,
    42: _skill_table(5),
    40: _skill_table(4),
}
ATTACK_FIELDS: tuple[str, ...] = tuple(dict.fromkeys(name for table in _TABLES.values() for name, _, _ in table.fields))


def _joined(values: Iterable[float]) -> str | None:
    """Several values of one attack as one text, `0 1 3`, so a list of attacks keeps them apart."""
    return " ".join(f"{value:g}" for value in values) or None


def _value(name: str, values: tuple[float, ...]) -> AttackValue:
    if name.startswith("attack_buff_list"):
        return _joined(slot for slot in values if slot != _UNUSED_BUFF_SLOT)
    if len(values) != 1:
        return _joined(values) if any(values) else None
    value = values[0]
    if name in _ANGLES:
        return round(math.degrees(value), _ANGLE_DIGITS)
    return value / _RATE_UNITS_PER_PERCENT if name in _RATES else value


def decode_attack(blocks: AttackBlocks) -> dict[str, AttackValue]:
    """The named fields of one attack event's blocks."""
    fields: dict[str, AttackValue] = {}
    for block in blocks:
        table = _TABLES.get(len(block))
        for name, kind, offset in table.fields if table else ():
            fields[name] = _value(name, struct.unpack_from(f"<{kind}", block, offset))
    return fields


def attack_fields(event_indexes: Sequence[int], attacks: Mapping[int, AttackBlocks]) -> dict[str, list[AttackValue]]:
    """Per field one value for each attack of an action, in event order.

    An attack without the field, such as the arrow fields of a melee attack,
    has None there, so entry n of every field belongs to attack n. A field no
    attack of the action has is an empty list.
    """
    decoded = [decode_attack(attacks[index]) for index in event_indexes if index in attacks]
    columns = {name: [attack.get(name) for attack in decoded] for name in ATTACK_FIELDS}
    return {name: values if any(value is not None for value in values) else [] for name, values in columns.items()}
