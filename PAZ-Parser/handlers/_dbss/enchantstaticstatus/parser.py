"""Parse enchantstaticstatus.dbss: one block per (enchant key, level).

The enchant key is the u32 that `itemenchant.dbss` stores just before an
item's Korean name; many items share one key. Block `level` holds the stats of
the item at that level and what the attempt to reach it costs.

The block grew over the clients, and each change is a layout: the zero bytes at
`+0x4E` went from 68 to 72 and 80, the swim speed, the cannon values, the aid
items and the last flags came in one after the other, and the dice scale after
the defense values went away. `LAYOUTS` holds what each one stores. Nothing in
the file names its layout, so it is read with the first layout, in client
order, whose blocks all end at their last byte.
Layouts and evidence are in docs/file-formats/dbss/enchantstaticstatus_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Sequence
from dataclasses import dataclass
from enum import Enum, auto

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import parse_pabr_u32_offset_rows
from _common.record_reader import RecordReader

FILE_NAME = "enchantstaticstatus.dbss"

# key = level << 24 | enchant_key
_LEVEL_SHIFT = 24
_ENCHANT_KEY_MASK = 0x00FFFFFF

# +0x00 to +0x42: key, level, material and count, perfect enhancement count,
# black_count_for_item_market, its total over the levels (always 0, the server
# fills it in), success rate, the two failure rates,
# durability, durability lost on failure, recover_max_endurance,
# do_not_cron_key, durability lost by a perfect enhancement, max HP.
_HEADER = struct.Struct("<IBIQQQ8xIIIHHHBHf")
_U32 = struct.Struct("<I")
_F32 = struct.Struct("<f")
# Seven stats, three f32 each (melee, ranged, magic): added damage, the
# hidden values, AP min, AP max, AP display, damage reduction, evasion.
_LANE_STATS = struct.Struct("<21f")
_ADDED_DAMAGE, _AP_MIN, _AP_MAX, _AP_DISPLAY = 0, 2, 3, 4
_LANES = 3
# The attack kinds of the three lanes, in file order. Per-lane fields end in these.
_LANE_NAMES = ("melee", "ranged", "magic")
# Stat 1 is three single values, not one per lane: the HiddenMonsterDDD,
# HiddenMonsterDPV and HiddenPcDDD columns. The client file stores 0 in all.
_HIDDEN_STAT = 1
_HIDDEN_MONSTER_DDD, _HIDDEN_MONSTER_DPV, _HIDDEN_PC_DDD = (_HIDDEN_STAT * _LANES + slot for slot in range(_LANES))
# After the lane stats: skill_key, `skill_no << 16 | level` as in skill.dbss; the SkillNo
# column is the high half.
_SKILL_NO_SHIFT = 16
# After the effect script, 13 bytes: is_notify_world, what a failed attempt
# does (the EnchantType column), item_market_added_price, an unknown u32,
# the two market filters and enchant_stack_only_one.
_AFTER_SCRIPT = struct.Struct("<BBII2Bx")
# Fail results: the client's danger types (Safe, Broken, Gradedown); 0 is
# stored on attempts that cannot fail.
FAIL_CANNOT_FAIL, FAIL_SAFE, FAIL_DESTROYED, FAIL_DOWNGRADE = 0, 1, 2, 3
# Per lane: evasion, hidden evasion, damage reduction, hidden damage reduction.
# Lane stats 6 and 5 hold the same evasion and damage reduction in every block.
_DEFENSE = struct.Struct("<4f")
_DEFENSE_FIELDS = ("evasion", "hidden_evasion", "damage_reduction", "hidden_damage_reduction")
# The ReservationExtraMaxRate, ReservationExtraGetRate and ReservationSellRate
# columns (three i32, -1 is an empty cell, empty in every block), then the
# life main and sub type, life stat, group level, the new perfect enhancement
# item, count and durability loss, prevent cron count, three adjust values, max
# food and its text_no.
_EMPTY_RESERVATION_RATES = b"\xff" * 12
_RESERVATION_RATES = struct.Struct(f"{len(_EMPTY_RESERVATION_RATES)}s")
_LATE_FIELDS = struct.Struct("<BBfBIqHq3fi4x")
# varied_cannon_cool_time, _accuracy, _max_length and _max_angle.
_CANNON = struct.Struct("<4i")
_DAMAGE_RATE_SIZE = 4
# The flags at the end of the block, in file order, and how each is stored.
_FOOTER_CODES = {"is_cronable": "B", "is_guild_rental": "B", "need_perfect_enchant_stack": "I"}


class AidItems(Enum):
    """How a block stores the items an attempt can use as an aid."""

    NONE = auto()
    # One u32, 0 for none.
    SINGLE = auto()
    # A u32 count and that many u32.
    LIST = auto()


@dataclass(frozen=True)
class BlockLayout:
    """One documented Block shape. `number` is its Layout N in the doc."""

    number: int
    # Bytes from varied_recov_mp to varied_possessable_weight, 0 in every block.
    unknown_4e_size: int
    # damage_rate, the u32 between the defense values and the reservation rates.
    has_damage_rate: bool
    aid_items: AidItems
    # The last fields of the block, keys of _FOOTER_CODES.
    footer: tuple[str, ...]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    has_cannon: bool = True
    has_swim_speed: bool = True
    # The failure rate that is the downgrade rate: the client's code names the
    # first enchant_broken_rate and the second enchant_down_rate up to
    # Layout 8. Both are 0 there, and only the first has values later.
    downgrade_rate_index: int = 0

    @property
    def varied(self) -> struct.Struct:
        """Max MP, HP and MP regen, weight, suspension, swim speed and socket
        count. The names follow the Enchant_* sheet columns."""
        swim_speed = "i" if self.has_swim_speed else ""
        return struct.Struct(f"<ifi{self.unknown_4e_size}xqi{swim_speed}B")

    @property
    def footer_struct(self) -> struct.Struct:
        return struct.Struct("<" + "".join(_FOOTER_CODES[name] for name in self.footer))


_RENTAL_AND_STACK = ("is_guild_rental", "need_perfect_enchant_stack")
_FULL_FOOTER = ("is_cronable", *_RENTAL_AND_STACK)

# Newest first.
LAYOUTS = (
    BlockLayout(11, 80, False, AidItems.LIST, _FULL_FOOTER, (ClientRange(3561),)),
    BlockLayout(10, 72, False, AidItems.LIST, _FULL_FOOTER, (ClientRange(3356, 3537),)),
    BlockLayout(9, 72, False, AidItems.LIST, _RENTAL_AND_STACK, (ClientRange(3012, 3349),)),
    BlockLayout(8, 68, False, AidItems.LIST, _RENTAL_AND_STACK, (ClientRange(2919, 3002),), downgrade_rate_index=1),
    BlockLayout(7, 68, True, AidItems.LIST, _RENTAL_AND_STACK, (ClientRange(2794, 2907),), downgrade_rate_index=1),
    BlockLayout(6, 68, True, AidItems.SINGLE, _RENTAL_AND_STACK, (ClientRange(1642, 2783),), downgrade_rate_index=1),
    BlockLayout(5, 68, True, AidItems.SINGLE, ("is_guild_rental",), (ClientRange(1547, 1636),),
                downgrade_rate_index=1),
    BlockLayout(4, 68, True, AidItems.SINGLE, (), (ClientRange(1466, 1537),), downgrade_rate_index=1),
    BlockLayout(3, 68, True, AidItems.NONE, (), (ClientRange(1340, 1462),), downgrade_rate_index=1),
    BlockLayout(2, 68, True, AidItems.NONE, (), (ClientRange(1309, 1338),), has_cannon=False,
                downgrade_rate_index=1),
    BlockLayout(1, 68, True, AidItems.NONE, (), (ClientRange(1210, 1304),), has_cannon=False,
                has_swim_speed=False, downgrade_rate_index=1),
)

# Rates are stored in millionths; shown as a percentage.
_RATE_PER_PERCENT = 10_000


@dataclass(frozen=True)
class _Header:
    material_item_id: int
    material_count: int
    perfect_count: int
    success_rate: int
    downgrade_rate: int
    max_durability: int
    fail_durability_loss: int
    perfect_durability_loss: int
    max_hp: float


def split_enchant_status_key(key: int) -> tuple[int, int]:
    """`(enchant_key, level)` of an offset key."""
    return key & _ENCHANT_KEY_MASK, key >> _LEVEL_SHIFT


def parse_enchantstaticstatusoffset_records(data: bytes) -> list[dict]:
    """The offset rows with the key split into enchant key and level."""
    records = []
    for row in parse_pabr_u32_offset_rows(data):
        enchant_key, level = split_enchant_status_key(row.entry_id)
        records.append({
            "enchant_key": enchant_key,
            "level": level,
            "data_offset": row.offset,
            "data_size": row.size,
        })
    return records


def _read_header(
    reader: RecordReader, layout: BlockLayout, enchant_key: int, level: int,
) -> tuple[_Header, dict]:
    """The cost and durability fields, and the fields kept as they are stored."""
    (stored_key, stored_level, material, count, perfect_count, black_count_for_item_market,
     rate, failure_rate_1, failure_rate_2, durability, fail_loss, recover_max_endurance, _do_not_cron_key,
     perfect_loss, max_hp) = reader.unpack(_HEADER)
    if (stored_key, stored_level) != (enchant_key, level):
        raise ValueError(
            f"enchantstaticstatus block {enchant_key}/{level} stores {stored_key}/{stored_level}"
        )
    downgrade_rate = (failure_rate_1, failure_rate_2)[layout.downgrade_rate_index]
    max_mp, recov_hp, recov_mp, weight, suspension, *swim_speed, socket_count = reader.unpack(layout.varied)
    header = _Header(material, count, perfect_count, rate, downgrade_rate, durability, fail_loss, perfect_loss, max_hp)
    return header, {
        "black_count_for_item_market": black_count_for_item_market,
        "recover_max_endurance": recover_max_endurance,
        "varied_max_mp": max_mp,
        "varied_recov_hp": recov_hp,
        "varied_recov_mp": recov_mp,
        "varied_possessable_weight": weight,
        "varied_suspension": suspension,
        "varied_swim_speed_rate": swim_speed[0] if swim_speed else None,
        "socket_count": socket_count,
    }


def _stat_lanes(lane_stats: tuple[float, ...], stat: int) -> tuple[float, ...]:
    """The melee, ranged and magic value of one lane stat."""
    return lane_stats[stat * _LANES:(stat + 1) * _LANES]


def _per_lane(name: str, lanes: Sequence[float | str]) -> dict:
    """The three lanes as stored: `<name>_melee`, `<name>_ranged`, `<name>_magic`."""
    return {f"{name}_{lane_name}": value for lane_name, value in zip(_LANE_NAMES, lanes, strict=True)}


def _lane_fields(name: str, lanes: Sequence[float]) -> dict:
    """The highest lane rounded under the plain name, then each lane as stored.

    The lanes differ on many blocks (a bow has only ranged AP) and some values
    are below 0 or end in .5, so only the per-lane fields are exact.
    """
    return {name: round(max(lanes)), **_per_lane(name, lanes)}


def _read_dice_and_accuracy(reader: RecordReader) -> dict:
    """Three (AP dice text, accuracy) pairs, one per lane."""
    dice: list[str] = []
    accuracy: list[float] = []
    for _ in range(_LANES):
        dice.append(reader.text(wide=True))
        accuracy.extend(reader.unpack(_F32))
    return {**_lane_fields("accuracy", accuracy), **_per_lane("dice", dice)}


def _defense_fields(defense: list[tuple[float, ...]]) -> dict:
    """The four defense values, each with its lanes."""
    fields: dict = {}
    for slot, name in enumerate(_DEFENSE_FIELDS):
        fields.update(_lane_fields(name, [lane[slot] for lane in defense]))
    return fields


def _read_aids_and_footer(reader: RecordReader, layout: BlockLayout) -> dict:
    """The aid items, and the flags after them. A flag the layout does not store is None."""
    aids: list[int] = []
    if layout.aid_items is AidItems.LIST:
        (count,) = reader.unpack(_U32)
        aids = list(reader.unpack(struct.Struct(f"<{count}I")))
    elif layout.aid_items is AidItems.SINGLE:
        aids = [aid for aid in reader.unpack(_U32) if aid]
    stored = dict(zip(layout.footer, reader.unpack(layout.footer_struct), strict=True))
    flags = {name: bool(stored[name]) if name in stored else None for name in ("is_cronable", "is_guild_rental")}
    return {
        "aid_item_ids": aids,
        **flags,
        "need_perfect_enchant_stack": stored.get("need_perfect_enchant_stack"),
    }


def _read_late_fields(reader: RecordReader, layout: BlockLayout, label: str) -> dict:
    """Everything from the defense values to the end of the block."""
    if layout.has_damage_rate:
        reader.skip(_DAMAGE_RATE_SIZE)
    if reader.unpack(_RESERVATION_RATES)[0] != _EMPTY_RESERVATION_RATES:
        raise ValueError(f"{label}: the reservation rates are not three -1 values")
    (life_main_type, life_sub_type, life_stat, group_level, new_perfect_item, new_perfect_count,
     new_perfect_loss, prevent_cron_count, adjust_strength, adjust_speed, adjust_health,
     max_food) = reader.unpack(_LATE_FIELDS)
    cannon_cool_time = reader.unpack(_CANNON)[0] if layout.has_cannon else None
    aids_and_footer = _read_aids_and_footer(reader, layout)
    if not reader.at_end():
        raise ValueError(f"{label}: {reader.remaining()} bytes left after the footer")
    return {
        **aids_and_footer,
        "life_main_type": life_main_type,
        "life_sub_type": life_sub_type,
        "life_stat": life_stat,
        "group_level": group_level,
        "new_perfect_enchant_item_id": new_perfect_item,
        "new_perfect_enchant_item_count": new_perfect_count,
        "new_perfect_enchant_durability_loss": new_perfect_loss,
        "prevent_cron_count": prevent_cron_count,
        "adjust_strength": adjust_strength,
        "adjust_speed": adjust_speed,
        "adjust_health": adjust_health,
        "varied_max_food": max_food,
        "varied_cannon_cool_time": cannon_cool_time,
    }


def _enhancement_fields(header: _Header, level: int, fail_result: int) -> dict:
    """What the attempt to reach `level` costs; all None on level 0, the base item."""
    if not level:
        return {
            "material_item_id": None,
            "material_count": None,
            "success_chance": None,
            "fail_result": None,
            "downgrade_chance": None,
            "fail_durability_loss": None,
            "perfect_count": None,
            "perfect_durability_loss": None,
        }
    has_perfect = header.perfect_count > 0
    return {
        "material_item_id": header.material_item_id,
        "material_count": header.material_count,
        "success_chance": header.success_rate / _RATE_PER_PERCENT,
        "fail_result": fail_result,
        # The chance a failure drops a level; 100 on nearly every downgrade attempt.
        "downgrade_chance": header.downgrade_rate / _RATE_PER_PERCENT,
        "fail_durability_loss": header.fail_durability_loss,
        # None sorts last and exports empty: no perfect enhancement.
        "perfect_count": header.perfect_count if has_perfect else None,
        "perfect_durability_loss": header.perfect_durability_loss if has_perfect else None,
    }


def _parse_block(data: bytes, layout: BlockLayout, row: dict) -> dict:
    enchant_key, level = row["enchant_key"], row["level"]
    label = f"enchantstaticstatus block {enchant_key}/{level}"
    start = row["data_offset"]
    reader = RecordReader(data, start, start + row["data_size"], label)
    header, stored = _read_header(reader, layout, enchant_key, level)
    lane_stats = reader.unpack(_LANE_STATS)
    (skill_key,) = reader.unpack(_U32)
    description_kr = reader.text(wide=True)
    effects = reader.text(wide=True)
    (is_notify_world, fail_result, item_market_added_price, _unknown_after_script,
     market_filter_1, market_filter_2) = reader.unpack(_AFTER_SCRIPT)
    dice_and_accuracy = _read_dice_and_accuracy(reader)
    defense = [reader.unpack(_DEFENSE) for _ in range(_LANES)]
    late = _read_late_fields(reader, layout, label)
    return {
        # The offset key, which names one level of one enchant key.
        "status_key": level << _LEVEL_SHIFT | enchant_key,
        "enchant_key": enchant_key,
        "level": level,
        **_enhancement_fields(header, level, fail_result),
        "max_durability": header.max_durability,
        **_lane_fields("ap_min", _stat_lanes(lane_stats, _AP_MIN)),
        **_lane_fields("ap_max", _stat_lanes(lane_stats, _AP_MAX)),
        # Ends in .5 on many blocks, so it has no rounded plain field.
        **_per_lane("ap_display", _stat_lanes(lane_stats, _AP_DISPLAY)),
        **dice_and_accuracy,
        **_defense_fields(defense),
        # Ships and wagons show it as Max Durability, their HP.
        "max_hp": round(header.max_hp),
        **_lane_fields("added_damage", _stat_lanes(lane_stats, _ADDED_DAMAGE)),
        "hidden_monster_ddd": lane_stats[_HIDDEN_MONSTER_DDD],
        "hidden_monster_dpv": lane_stats[_HIDDEN_MONSTER_DPV],
        "hidden_pc_ddd": lane_stats[_HIDDEN_PC_DDD],
        "effects": effects,
        "description_kr": description_kr,
        "skill_key": skill_key,
        "skill_no": skill_key >> _SKILL_NO_SHIFT,
        "is_notify_world": bool(is_notify_world),
        "item_market_added_price": item_market_added_price,
        "market_filter_1": market_filter_1,
        "market_filter_2": market_filter_2,
        **stored,
        **late,
    }


def _read_blocks(data: bytes, rows: list[dict], layout: BlockLayout) -> list[dict]:
    records = [_parse_block(data, layout, row) for row in rows]
    records.sort(key=lambda record: (record["enchant_key"], record["level"]))
    return records


def parse_enchantstaticstatus_records(data: bytes, offset_data: bytes) -> list[dict]:
    """One record per block, sorted by enchant key, then level, read with the
    first layout (in client order) whose blocks all end at their last byte.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    rows = parse_enchantstaticstatusoffset_records(offset_data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_blocks(data, rows, layout))
