"""`solareoptionstaticstatusmanager.bss`: the Arena of Solare rank tiers and equipment presets.

    PABR | 4 x Mode | common values | u64 count | u32[count] unknown_item_keys
    | bytes[3] | 48 x Preset | f32[8] | u32 n | n x Footprint Tier (Layout 7 only)
    | String Table | u32 table_start | u32 0
    Mode:   79-byte head (u8 game_mode first) | 8 x Group
    Group:  41-byte head (u8 rank_group first) | u64 tier_count | tier_count x Tier
    Tier:   u32 min_rating | u32 max_ranking | u16 rank_tier_key | 6 x u32 string index
            | 9 x Item List (u64 item_count | item_count x (u32 item_key, u32, u64 count))
    Preset: u8 class_type | f32 | f32 | u64 n | n x Preset Item | u64 m | m x Preset Item
    Preset Item: u32 item_key | i32 | u8 equip_slot_no | u8 index
    Footprint Tier: u32 emblem_texture | u32 name (string indices) | u32 | u32

Every array but the counted ones has a fixed length. Layout 7 (client 3537
on) adds the Footprint Tiers after the eight f32, and Layout 6 (clients 3473 to
3483) ends at them. Layouts 1 to 5 (clients 3302 to 3464) store one item per
list, as three Item Blocks per tier in place of the nine Item Lists:

    Item Block: 3 x u32 item_key | 3 x u64 count

Layout 4 has no `unknown_modes_65`. Layout 3 also lacks `unknown_modes_5d`,
`unknown_modes_61` and the eight f32. Layout 2 also has 38 presets, and Layout 1
also lacks the 3 bytes after the item keys. A value its layout does not have is None. A file is
read with the first layout, in client order, whose values end where the string
table starts. Full layouts in
docs/file-formats/bss/solareoptionstaticstatusmanager_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any, NamedTuple

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs
from _common.pabr_strings import HEADER_SIZE, U32_SIZE, check_rows_end, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "solareoptionstaticstatusmanager.bss"
MODE_COUNT = 4
GROUP_COUNT = 8
PRESET_COUNT = 48
# Layouts 1 and 2: the shared preset is at index 37.
OLD_PRESET_COUNT = 38
ITEM_LIST_COUNT = 9

_U64 = struct.Struct("<Q")

_MODE_HEAD = struct.Struct("<BBIIBf8IfIIiIIII")
_MODE_FIELDS = (
    "game_mode", "unknown_01", "unknown_02", "unknown_06", "unknown_0a", "unknown_0b",
    "unknown_0f", "unknown_13", "unknown_17", "unknown_1b", "unknown_1f", "unknown_23", "unknown_27", "unknown_2b",
    "unknown_2f", "unknown_33", "unknown_37", "unknown_3b", "unknown_3f", "unknown_43", "unknown_47", "unknown_4b",
)
_GROUP_HEAD = struct.Struct("<BffHHHB3fB3fQ")
_TIER_HEAD = struct.Struct("<IIH6I")
_TIER_STRINGS = (
    "description",
    "icon_texture",
    "match_slot_right_frame",
    "match_slot_left_frame",
    "hp_widget_right_frame",
    "hp_widget_left_frame",
)
_LIST_ITEM = struct.Struct("<IIQ")
_LIST_ITEM_FIELDS = ("item_key", "unknown_04", "count")

# One item per list, for three lists: the keys, then the counts.
_ITEM_BLOCK = struct.Struct("<3I3Q")
_ITEM_BLOCK_COUNT = 3
_ITEM_BLOCK_LISTS = 3

# The fixed values after the modes, up to the string refs.
_COMMON = struct.Struct("<fBf9Q3I")
_COMMON_TAIL_FIELDS = ("unknown_modes_5d", "unknown_modes_61", "unknown_modes_65")
_ITEM_KEYS_TAIL = struct.Struct("<3s")
# class_type, unknown_01, unknown_05; the u64 equip_count follows.
_PRESET_HEAD = struct.Struct("<Bff")
_PRESET_ITEM = struct.Struct("<IiBB")
_PRESET_ITEM_FIELDS = ("item_key", "unknown_04", "equip_slot_no", "index")
_TAIL = struct.Struct("<8f")
_FOOTPRINT_TIER = struct.Struct("<4I")
_FOOTPRINT_TIER_FIELDS = ("emblem_texture", "name", "unknown_08", "unknown_0c")
_FOOTPRINT_TIER_STRINGS = ("emblem_texture", "name")


@dataclass(frozen=True)
class SolareLayout:
    """One documented layout. `number` is its Layout N in the doc."""

    number: int
    has_footprint_tiers: bool = False
    # Nine counted lists per tier, or three blocks of three single items.
    has_item_lists: bool = True
    # How many of `_COMMON_TAIL_FIELDS` the file has.
    common_tail_count: int = len(_COMMON_TAIL_FIELDS)
    has_item_keys_tail: bool = True
    preset_count: int = PRESET_COUNT
    # The eight f32 after the presets.
    has_tail: bool = True
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    SolareLayout(7, has_footprint_tiers=True, clients=(ClientRange(3537),)),
    SolareLayout(6, clients=(ClientRange(3473, 3483),)),
    SolareLayout(5, has_item_lists=False, clients=(ClientRange(3464, 3464),)),
    SolareLayout(4, has_item_lists=False, common_tail_count=2, clients=(ClientRange(3412, 3458),)),
    SolareLayout(3, has_item_lists=False, common_tail_count=0, has_tail=False, clients=(ClientRange(3381, 3402),)),
    SolareLayout(
        2,
        has_item_lists=False,
        common_tail_count=0,
        preset_count=OLD_PRESET_COUNT,
        has_tail=False,
        clients=(ClientRange(3364, 3373),),
    ),
    SolareLayout(
        1,
        has_item_lists=False,
        common_tail_count=0,
        has_item_keys_tail=False,
        preset_count=OLD_PRESET_COUNT,
        has_tail=False,
        clients=(ClientRange(3302, 3356),),
    ),
)


class SolareOptionFile(NamedTuple):
    modes: list[dict]
    # The values between the modes and the presets, by their doc names.
    common: dict
    equip_presets: list[dict]
    # The eight f32 after the presets; empty in Layouts 1 to 3.
    tail: list[float]
    # The Solare footprint tiers; empty before Layout 7.
    footprint_tiers: list[dict]


def _counted(reader: RecordReader, item: struct.Struct, fields: Sequence[str], what: str) -> list[dict]:
    """A u64 count, then that many `item` structs as `fields` -> values."""
    (count,) = reader.unpack(_U64)
    if count * item.size > reader.remaining():
        raise ValueError(f"{FILE_NAME} {what} count {count:,} at 0x{reader.pos - _U64.size:X} runs past the end")
    return [dict(zip(fields, reader.unpack(item), strict=True)) for _ in range(count)]


def _read_item_block(reader: RecordReader) -> list[list[dict]]:
    """The three lists of an Item Block, in the shape of an Item List: one item, or none for item key 0."""
    values = reader.unpack(_ITEM_BLOCK)
    keys, counts = values[:_ITEM_BLOCK_LISTS], values[_ITEM_BLOCK_LISTS:]
    return [
        [{"item_key": key, "unknown_04": None, "count": count}] if key else []
        for key, count in zip(keys, counts, strict=True)
    ]


def _read_item_lists(reader: RecordReader, layout: SolareLayout) -> list[list[dict]]:
    if layout.has_item_lists:
        return [_counted(reader, _LIST_ITEM, _LIST_ITEM_FIELDS, "item list") for _ in range(ITEM_LIST_COUNT)]
    return [items for _ in range(_ITEM_BLOCK_COUNT) for items in _read_item_block(reader)]


def _read_tier(reader: RecordReader, strings: list[str], layout: SolareLayout) -> dict:
    min_rating, max_ranking, rank_tier_key, *refs = reader.unpack(_TIER_HEAD)
    tier = {"min_rating": min_rating, "max_ranking": max_ranking, "rank_tier_key": rank_tier_key}
    for field, index in zip(_TIER_STRINGS, refs, strict=True):
        tier[field] = index
        tier[f"{field}_key"] = string_at(strings, index)
    tier["item_lists"] = _read_item_lists(reader, layout)
    return tier


def _read_group(reader: RecordReader, strings: list[str], layout: SolareLayout) -> dict:
    values = reader.unpack(_GROUP_HEAD)
    group = {
        "rank_group": values[0],
        "unknown_01": values[1],
        "unknown_05": values[2],
        "unknown_09": values[3],
        "unknown_0b": values[4],
        "unknown_0d": values[5],
        "unknown_0f": values[6],
        "unknown_10": list(values[7:10]),
        "unknown_1c": values[10],
        "unknown_1d": list(values[11:14]),
        "tier_count": values[14],
    }
    group["tiers"] = [_read_tier(reader, strings, layout) for _ in range(group["tier_count"])]
    return group


def _read_mode(reader: RecordReader, strings: list[str], layout: SolareLayout) -> dict:
    mode: dict[str, Any] = dict(zip(_MODE_FIELDS, reader.unpack(_MODE_HEAD), strict=True))
    mode["groups"] = [_read_group(reader, strings, layout) for _ in range(GROUP_COUNT)]
    return mode


def _read_common(reader: RecordReader, strings: list[str], layout: SolareLayout) -> dict:
    values = reader.unpack(_COMMON)
    common_tail = reader.unpack(struct.Struct(f"<{layout.common_tail_count}I"))
    (item_count,) = reader.unpack(_U64)
    common = {
        "unknown_modes_00": values[0],
        "unknown_modes_04": values[1],
        "unknown_modes_05": values[2],
        "unknown_modes_09": list(values[3:12]),
        "unknown_win_str_ref": values[12],
        "unknown_draw_str_ref": values[13],
        "unknown_lose_str_ref": values[14],
        **dict.fromkeys(_COMMON_TAIL_FIELDS),
        # Older layouts have fewer of these.
        **dict(zip(_COMMON_TAIL_FIELDS, common_tail, strict=False)),
        "unknown_item_count": item_count,
    }
    for field in ("unknown_win_str_ref", "unknown_draw_str_ref", "unknown_lose_str_ref"):
        common[f"{field}_text"] = string_at(strings, common[field])
    if item_count * U32_SIZE > reader.remaining():
        raise ValueError(f"{FILE_NAME} item key count {item_count:,} runs past the end")
    common["unknown_item_keys"] = list(reader.unpack(struct.Struct(f"<{item_count}I")))
    common["unknown_item_keys_00"] = reader.unpack(_ITEM_KEYS_TAIL)[0].hex(" ") if layout.has_item_keys_tail else None
    return common


def _read_preset(reader: RecordReader) -> dict:
    class_type, unknown_01, unknown_05 = reader.unpack(_PRESET_HEAD)
    equip_items = _counted(reader, _PRESET_ITEM, _PRESET_ITEM_FIELDS, "equip item")
    jewel_items = _counted(reader, _PRESET_ITEM, _PRESET_ITEM_FIELDS, "jewel item")
    return {
        "class_type": class_type,
        "unknown_01": unknown_01,
        "unknown_05": unknown_05,
        "equip_count": len(equip_items),
        "equip_items": equip_items,
        "jewel_count": len(jewel_items),
        "jewel_items": jewel_items,
    }


def _read_footprint_tiers(reader: RecordReader, strings: list[str]) -> list[dict]:
    """The u32-counted footprint tiers, each string index also as `<field>_key`."""
    tiers = read_counted_structs(reader, _FOOTPRINT_TIER, _FOOTPRINT_TIER_FIELDS, f"{FILE_NAME} footprint tier")
    return [
        {**tier, **{f"{field}_key": string_at(strings, tier[field]) for field in _FOOTPRINT_TIER_STRINGS}}
        for tier in tiers
    ]


def _parse_with(data: bytes, end: int, strings: list[str], layout: SolareLayout) -> SolareOptionFile:
    reader = RecordReader(data, HEADER_SIZE - U32_SIZE, end, FILE_NAME)
    modes = [_read_mode(reader, strings, layout) for _ in range(MODE_COUNT)]
    common = _read_common(reader, strings, layout)
    presets = [_read_preset(reader) for _ in range(layout.preset_count)]
    tail = list(reader.unpack(_TAIL)) if layout.has_tail else []
    footprint_tiers = _read_footprint_tiers(reader, strings) if layout.has_footprint_tiers else []
    check_rows_end(data, reader.pos, f"{FILE_NAME} values")
    return SolareOptionFile(modes, common, presets, tail, footprint_tiers)


def parse_solareoption_file(data: bytes) -> SolareOptionFile:
    """The modes, common values, presets, tail values and footprint tiers.

    Raises ValueError on a bad magic or trailer, or when under no layout the
    counts stay inside the string table and the values end where it starts.
    """
    end = checked_string_table_start(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_with(data, end, strings, layout))


def tier_records(parsed: SolareOptionFile) -> list[dict]:
    """One record per tier, in file order, with its game mode and rank group.

    The unused modes have no tiers, so they add no record.
    """
    return [
        {"game_mode": mode["game_mode"], "rank_group": group["rank_group"], **tier}
        for mode in parsed.modes
        for group in mode["groups"]
        for tier in group["tiers"]
    ]
