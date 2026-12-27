"""Every documented Block layout read back from a small built file."""

from __future__ import annotations

import struct

import pytest

from .parser import parse_enchantstaticstatus_records

_KZARKA_GAUNTLET = 662
_PRI = 16
_CONCENTRATED_BLACK_STONE = 16004
_HAMMER_OF_LOYALTY = 45077
_MAX_DURABILITY = 100
_DOWNGRADE_RATE = 1_000_000
# More than a u16 holds.
_PERFECT_STACK = 70_000
_LEVEL_SHIFT = 24
_LAYOUT_NUMBERS = range(1, 12)
# Size of unknown_4e, 68 in the older layouts.
_UNKNOWN_4E_SIZES = {11: 80, 10: 72, 9: 72}
_OLD_UNKNOWN_4E_SIZE = 68
_SUSPENSION = 64
# Lane stat 1 (the three hidden values), set apart so a swap shows. The client
# file stores 0 in all of them.
_HIDDEN_VALUES = (1.0, 2.0, 3.0)
# The tail defense values (evasion, hidden evasion, damage reduction, hidden
# damage reduction) of the melee, ranged and magic lanes. Each value differs per
# lane and damage reduction has a negative and a half lane, as some client
# blocks do.
_DEFENSE_LANES = (
    (16.0, 0.0, 3.0, 5.0),
    (15.0, 30.0, -2.0, 3.0),
    (14.0, 29.0, 33.5, 4.0),
)

# Kzarka Gauntlet PRI has no ranged AP. The magic lane is changed so all three
# differ and its middle ends in .5.
_ADDED_DAMAGE_LANES = (10.0, 0.0, 1.0)
_AP_MIN_LANES = (96.0, 0.0, 28.0)
_AP_MAX_LANES = (100.0, 0.0, 33.0)
_AP_DISPLAY_LANES = (98.0, 0.0, 30.5)
_DICE_LANES = ("1D5+85", "1D1-1", "1D6+26")
_ACCURACY_LANES = (20.0, 0.0, 21.0)


def _str16(text: str) -> bytes:
    return struct.pack("<Q", len(text)) + text.encode("utf-16-le")


def _aids_and_footer(layout: int) -> bytes:
    """The Hammer of Loyalty as the aid item and every flag set, as far as `layout` stores them."""
    aids = b""
    if layout >= 4:
        aids = struct.pack("<I", _HAMMER_OF_LOYALTY)
    if layout >= 7:
        aids = struct.pack("<I", 1) + aids
    return (
        aids
        + (b"\x01" if layout >= 10 else b"")
        + (b"\x01" if layout >= 5 else b"")
        + (struct.pack("<I", _PERFECT_STACK) if layout >= 6 else b"")
    )


def _block(layout: int) -> bytes:
    """Kzarka Gauntlet PRI with one aid item, in the Block shape of `layout`."""
    unknown_4e = bytes(_UNKNOWN_4E_SIZES.get(layout, _OLD_UNKNOWN_4E_SIZE))
    swim_speed = bytes(4 if layout >= 2 else 0)
    cannon = bytes(16 if layout >= 3 else 0)
    failure_rates = (_DOWNGRADE_RATE, 0) if layout >= 9 else (0, _DOWNGRADE_RATE)
    return (
        struct.pack("<IBIQQQ8xIIIHHHBHf", _KZARKA_GAUNTLET, _PRI, _CONCENTRATED_BLACK_STONE, 1, 0, 11,
                    117_647, *failure_rates, _MAX_DURABILITY, 10, 10, 0, 0, 0.0)
        + struct.pack("<ifi", 0, 0.0, 0) + unknown_4e + struct.pack("<qi", 0, _SUSPENSION) + swim_speed + b"\x02"
        + struct.pack("<21f", *_ADDED_DAMAGE_LANES, *_HIDDEN_VALUES, *_AP_MIN_LANES, *_AP_MAX_LANES,
                      *_AP_DISPLAY_LANES, *([0.0] * 6))
        + struct.pack("<I", 0)
        + _str16("") + _str16("ITEM_EFFECT();")
        + struct.pack("<BBII2Bx", 1, 3, 1_000_000, 700_000, 1, 0)
        + b"".join(_str16(dice) + struct.pack("<f", value) for dice, value in zip(_DICE_LANES, _ACCURACY_LANES))
        + struct.pack("<12f", *(value for lane in _DEFENSE_LANES for value in lane))
        + (struct.pack("<I", 1_000_000) if layout <= 7 else b"")
        + b"\xff" * 12
        + struct.pack("<BBfBIqHq3fiI", 15, 0, 0.0, 0, 0, 0, 0, 0, 0.0, 0.0, 0.0, 0, 0)
        + cannon
        + _aids_and_footer(layout)
    )


def _files(layout: int, padding: int = 0) -> tuple[bytes, bytes]:
    """The main file with one block, `padding` zero bytes longer, and its PABR offset file."""
    block = _block(layout) + bytes(padding)
    block_start = 4
    data = struct.pack("<I", 1) + block
    rows = struct.pack("<III", _PRI << _LEVEL_SHIFT | _KZARKA_GAUNTLET, block_start, len(block))
    offset = b"PABR" + struct.pack("<I", 1) + rows + struct.pack("<III", 0, 8 + len(rows), 0)
    return data, offset


@pytest.mark.parametrize("layout", _LAYOUT_NUMBERS)
def test_each_layout_reads_the_same_block(layout: int) -> None:
    (record,) = parse_enchantstaticstatus_records(*_files(layout))

    assert (record["enchant_key"], record["level"], record["material_item_id"], record["max_durability"]) == (
        _KZARKA_GAUNTLET, _PRI, _CONCENTRATED_BLACK_STONE, _MAX_DURABILITY,
    )
    assert record["downgrade_chance"] == 100
    assert record["varied_suspension"] == _SUSPENSION
    assert (record["hidden_monster_ddd"], record["hidden_monster_dpv"], record["hidden_pc_ddd"]) == _HIDDEN_VALUES


@pytest.mark.parametrize("layout", _LAYOUT_NUMBERS)
def test_defense_values_keep_each_lane(layout: int) -> None:
    (record,) = parse_enchantstaticstatus_records(*_files(layout))

    for slot, name in enumerate(("evasion", "hidden_evasion", "damage_reduction", "hidden_damage_reduction")):
        lanes = tuple(record[f"{name}_{lane}"] for lane in ("melee", "ranged", "magic"))
        assert lanes == tuple(lane[slot] for lane in _DEFENSE_LANES)
        assert record[name] == round(max(lanes))


@pytest.mark.parametrize("layout", _LAYOUT_NUMBERS)
def test_attack_values_keep_each_lane(layout: int) -> None:
    (record,) = parse_enchantstaticstatus_records(*_files(layout))

    expected = {
        "added_damage": _ADDED_DAMAGE_LANES,
        "ap_min": _AP_MIN_LANES,
        "ap_max": _AP_MAX_LANES,
        "ap_display": _AP_DISPLAY_LANES,
        "accuracy": _ACCURACY_LANES,
        "dice": _DICE_LANES,
    }
    for name, lanes in expected.items():
        assert tuple(record[f"{name}_{lane}"] for lane in ("melee", "ranged", "magic")) == lanes
    for name in ("added_damage", "ap_min", "ap_max", "accuracy"):
        assert record[name] == round(max(expected[name]))


@pytest.mark.parametrize("layout", _LAYOUT_NUMBERS)
def test_a_field_the_layout_does_not_store_is_none(layout: int) -> None:
    (record,) = parse_enchantstaticstatus_records(*_files(layout))

    assert record["aid_item_ids"] == ([_HAMMER_OF_LOYALTY] if layout >= 4 else [])
    assert record["is_cronable"] is (True if layout >= 10 else None)
    assert record["is_guild_rental"] is (True if layout >= 5 else None)
    assert record["need_perfect_enchant_stack"] == (_PERFECT_STACK if layout >= 6 else None)
    assert record["varied_cannon_cool_time"] == (0 if layout >= 3 else None)
    assert record["varied_swim_speed_rate"] == (0 if layout >= 2 else None)


def test_a_block_of_no_documented_shape_raises() -> None:
    with pytest.raises(ValueError, match="fits no known layout"):
        parse_enchantstaticstatus_records(*_files(11, padding=1))
