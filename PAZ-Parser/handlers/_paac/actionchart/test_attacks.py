"""The attack fields of an action's record, from synthetic attack events."""

from __future__ import annotations

import math
import struct

import pytest

from _paac.actionchart.test_synthetic import _EMPTY, _chart, _event
from _paac.attacks import ATTACK_FIELDS, AttackBlocks, attack_fields, decode_attack
from _paac.layouts import LAYOUT_18, LAYOUT_39, ChartLayout
from _paac.parser import parse_chart

_UNUSED = 0xFF
# Per client the sizes of the attack, arrow and skill blocks, the weapon hand offset and the PvE / PvP slots.
_SIZES = pytest.mark.parametrize(
    ("layout", "sizes", "hand_type", "slots"),
    [(LAYOUT_39, (220, 218, 42), 0xD0, 5), (LAYOUT_18, (222, 216, 40), 0xD2, 4)],
    ids=["layout39", "layout18"],
)


def _attack_block(size: int, hand_type: int) -> bytes:
    block = bytearray(size)
    struct.pack_into("<I", block, 0x00, 0x0200)
    struct.pack_into("<f", block, 0x08, math.radians(60))
    struct.pack_into("<i", block, 0x44, 700_000)
    struct.pack_into("<HH", block, 0xB0, 1000, 450)
    struct.pack_into("<BB", block, hand_type, 4, 2)
    struct.pack_into("<BB", block, hand_type + 5, 10, 7)
    return bytes(block)


def _skill_block(size: int, slots: int) -> bytes:
    block = bytearray([_UNUSED] * size)
    struct.pack_into("<3hHH", block, 0, 0, 0, 0, 3357, 0)
    struct.pack_into("<BB", block, 0x0A, 0, 3)
    block[0x20] = 1
    block[0x20 + slots] = 2
    return bytes(block)


def _sized(block: bytes) -> bytes:
    return struct.pack("<Q", len(block)) + block


@_SIZES
def test_each_layout_names_the_fields_of_an_arrow_skill_attack(
    layout: ChartLayout, sizes: tuple[int, int, int], hand_type: int, slots: int
) -> None:
    arrow = struct.pack("<ffff", 15.0, 0.0, 5000.0, 150.0) + bytes(sizes[1] - 16)
    fields = struct.pack("<IIII", _EMPTY, _EMPTY, _EMPTY, 1) + _sized(_attack_block(sizes[0], hand_type))
    fields += struct.pack("<7I", *(_EMPTY,) * 7) + _sized(arrow) + _sized(_skill_block(sizes[2], slots)) + bytes(2)
    chart = parse_chart(_chart(layout, events=[_event(0x18, bytes(4)), _event(0x03, fields)]), "test.paac")
    assert chart.layout == layout.number
    assert list(chart.events.attacks) == [1]
    attack = decode_attack(chart.events.attacks[1])
    expected = {
        "attack_target_type": 0x0200, "attack_angle": 60.0, "attack_damage_division_min_rate": 70.0,
        "attack_length": 1000, "attack_bomb_length": 450, "attack_weapon_hand_type": 4, "attack_position_type": 2,
        "attack_max_targets": 10, "attack_max_targets_non_player": 7, "attack_arrow_height": 15.0,
        "attack_arrow_move_distance": 5000.0, "attack_arrow_radius": 150.0, "attack_skill_no": 3357,
        "attack_buff_list": "0 3", "attack_buff_list_for_player": None, "attack_buff_list_pve": "1", "attack_buff_list_pvp": "2",
        "attack_throw_position": None,
    }
    assert {name: attack[name] for name in expected} == expected


def test_entry_n_of_every_field_belongs_to_attack_n() -> None:
    melee: AttackBlocks = (_attack_block(220, 0xD0),)
    skill: AttackBlocks = (_attack_block(220, 0xD0), _skill_block(42, 5))
    fields = attack_fields([9, 4, 2], {2: skill, 9: melee})
    assert fields["attack_length"] == [1000, 1000]
    assert fields["attack_skill_no"] == [None, 3357]
    assert fields["attack_arrow_height"] == []


def test_an_action_without_attacks_has_every_field_empty() -> None:
    assert attack_fields([4], {}) == {name: [] for name in ATTACK_FIELDS}


def test_blocks_of_an_older_size_give_no_values() -> None:
    assert decode_attack((bytes(199), bytes(208), bytes(32))) == {}
