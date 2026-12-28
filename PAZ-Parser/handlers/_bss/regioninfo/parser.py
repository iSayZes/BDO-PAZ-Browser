"""`regioninfo.bss`: the world region table.

    PABR | u32 count | count x (head + two counted lists + tail)
    | string table | u32 string_table_start | u32 0

Layout 2 (client 2978 on) has a 210-byte head and a 171-byte tail. Layout 1
(clients 1762 to 1838) has a 361-byte head and a 139-byte tail with a counted
list of region keys in it (`layouts.py`). Nothing in the file names its
layout, so it is read with the first layout, in client order, whose records
end where the string table starts. Field names are Layout 2 offsets in both.

Records are byte-packed with no alignment, so they are walked, not searched
for. Region names come from LOC type 17 keyed by `region_key`; the string table
holds the Korean source names. Full layout in docs/file-formats/bss/regioninfo_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable, Iterator
from dataclasses import dataclass, replace
from functools import partial

from _common.binary import f32, u8, u16, u32, u64
from _common.client_versions import parse_with_layouts
from _common.pabr_strings import check_pabr, check_rows_end, read_string_table, string_at, string_table_start
from .layouts import (
    LAYOUTS,
    MUSIC,
    MUSIC_SLOTS,
    TAIL_LIST,
    TAIL_LIST_COUNT,
    RegionLayout,
    Span,
    UnknownFields,
    moved,
)


FILE_NAME = "regioninfo.bss"

_HEADER_SIZE = 8
_KEY_SIZE = 2
_U32_SIZE = 4
_I32 = struct.Struct("<i")
_I64 = struct.Struct("<q")
_VECTOR_SIZE = 12

# Head field offsets.
# The colour is stored blue, green, red (then a zero alpha byte).
_COLOR_BLUE = 0x02
_COLOR_GREEN = 0x03
_COLOR_RED = 0x04
_REGION_TYPE = 0x06
_NODE_WAR_DAY = 0x07
_IS_DESERT = 0x0F
_TERRITORY_KEY = 0x5A
_NAME_INDEX = 0x5C
_RETURN_POSITION_NAME_INDEX = 0x60
_CAPITAL_REGION_KEY = 0x64
_REGION_GROUP_KEY = 0x68
_NODE_KEY = 0x6F
# Named head fields by type. The names are the Region_Table columns (and the
# 2016 client's gc::RegionInfo members) whose values match these offsets.
_HEAD_U8 = {
    # RegionInfo getConquestSiegeType() and the war and town getters of the client Lua.
    "conquest_siege_type": 0x0B,
    # Set from the region type, and copied onto the region's territory
    # (territoryinfo_bss.md, is_king_territory_only and is_lord_territory_only).
    "is_king_war_zone_only": 0x13,
    "is_lord_war_zone_only": 0x14,
    "is_village_war_zone": 0x15,
    "is_king_or_lord_war_zone": 0x17,
    "is_main_town": 0x18,
    "is_minor_town": 0x19,
    "is_main_or_minor_town": 0x1A,
    "village_tax_level": 0x1D,
    "is_safe_zone": 0x0C,
    "is_arena_zone": 0x0D,
    "is_sea": 0x0E,
    "is_not_dig": 0x10,
    "is_ocean": 0x11,
    "is_prison": 0x12,
    "is_accessible_area": 0x1B,
    "is_node_access": 0x1C,
    "drop_group_reroll_count_of_sieger": 0x24,
    "is_locator": 0x25,
    "is_ancient_dungeon": 0x36,
    "is_escape": 0x37,
    "is_special_zone": 0x38,
    "is_vehicle_dead_zone": 0x39,
    "has_region_weather": 0x95,
    "is_free_revival_area": 0xD1,
}
_HEAD_U16 = {
    "village_tax_rate": 0x1E,
    # Each skill is one u32, the skill number above its level.
    "skill_level": 0x3A,
    "skill_level_2": 0x42,
    "skill_level_3": 0x4A,
    "night_skill_level": 0x52,
    "skill_no": 0x3C,
    "skill_no_2": 0x44,
    "skill_no_3": 0x4C,
    "night_skill_no": 0x54,
    "trade_origin_region_key": 0x66,
    "exploration_point": 0x93,
    # Each town NPC's dialogIndex, after its key.
    "warehouse_npc_dialog_index": 0xBB,
    "worker_npc_dialog_index": 0xBF,
    "stable_npc_dialog_index": 0xC3,
    "wharf_npc_dialog_index": 0xC7,
    "item_market_npc_dialog_index": 0xCB,
    "delivery_npc_dialog_index": 0xCF,
}
# The NPCs of the town: character keys, 0 for none. A u32 from Layout 3 on.
_HEAD_NPC_KEYS = {
    "warehouse_npc_key": 0xB9,
    "worker_npc_key": 0xBD,
    "stable_npc_key": 0xC1,
    "wharf_npc_key": 0xC5,
    "item_market_npc_key": 0xC9,
    "delivery_npc_key": 0xCD,
}
_HEAD_U32 = {
    # The sum of village_tax_rate over the file, on every record.
    "village_tax_rate_sum": 0x20,
    "villain_respawn_node_key": 0x26,
    "skill_apply_rate": 0x3E,
    "skill_apply_rate_2": 0x46,
    "skill_apply_rate_3": 0x4E,
    "night_skill_apply_rate": 0x56,
    "waypoint_key": 0x6B,
    "region_attribute_type": 0x73,
    "rain_tick_ready": 0xAD,
    "rain_tick_keep": 0xB1,
}
# RegionWeather_Table.SelectWeatherTime, -1 for an empty cell.
_SELECT_WEATHER_TIME = 0xB5
# The region's RegionWeather_Table row.
_HEAD_F32 = {
    "temperature": 0x99,
    "humidity": 0x9D,
    "oil_rate": 0xA1,
    "water_rate": 0xA5,
    "rain_amount": 0xA9,
}
_HEAD_POSITIONS = {
    "villain_respawn_position": 0x2A,
    "return_position": 0x83,
    # The mean position of a territory's nodes, on its capital only.
    "territory_center": 0x77,
}
_POSITION_SIZE = 3
# The u32 count of a list of positions, empty in every file so far, and the first offset after the count.
_HEAD_LIST_COUNT = 0x8F
_HEAD_LIST = 0x93
# Tail field offsets. The siege fields are node war stat limits: flat stats are
# f32, rates u32 on the 1,000,000 = 100% scale.
_IS_CHALLENGE_SIEGE = 0x00
# LimitMemberAtSiege holds `min,max`; 0xFFFF where the cell has no minimum.
_MIN_PARTICIPANTS = 0x01
_MAX_PARTICIPANTS = 0x03
_SIEGE_AP_LIMIT = 0x05
_SIEGE_DR_LIMIT = 0x09
_SIEGE_EVASION_LIMIT = 0x0D
_SIEGE_EVASION_RATE_LIMIT = 0x11
_SIEGE_HORSE_AP_LIMIT = 0x39
_SIEGE_SHIP_AP_LIMIT = 0x3D
_SIEGE_DR_RATE_LIMIT = 0x4D
_SIEGE_ACCURACY_LIMIT = 0x51
_SIEGE_ACCURACY_RATE_LIMIT = 0x55
_SIEGE_RESISTANCE_LIMITS = 0x59
# Stun, grapple, knockdown and knockback.
_RESISTANCE_COUNT = 4
_SIEGE_SPECIAL_EVASION_LIMIT = 0x69
# SiegeGuildVolunteerLimitCount: the war heroes a guild may bring.
_SIEGE_VOLUNTEER_LIMIT = 0x15
_SIEGE_OPTION_TYPE = 0x17
# The region's row in Head_LanguageData_17, 0 for none.
_TEXT_NO = 0x41
_IS_PVE_ARENA_ZONE = 0x45
_VILLAGE_SIEGE_SCORE = 0x47
_IS_WORLD_BOSS_REWARD = 0x18
# Region_Table.PremiumCharacterPossibleRegion on client 1784 and on the live client.
_IS_PREMIUM_CHARACTER_POSSIBLE_REGION = 0x6D
# Region_Table.InstanceMapKey, 0xFFFF for none.
_INSTANCE_MAP_KEY = 0x4B
# The Region_Table columns EscapePoint, RevivePoint and TownPoint, (0, 0, 0)
# for none. A player who dies in the region and picks the nearest node comes
# back at revive_point, the nearest town at town_point.
_TAIL_POSITIONS = {
    "escape_point": 0x19,
    "revive_point": 0x25,
    "town_point": 0x6E,
    "siege_freecam_position": 0x7A,
}
# Layout 1 only, from the end of its tail list.
_SIEGE_OCCUPY_GUILD_WAR = 0x0C
_SIEGE_GUILD_TOTAL_COST = 0x0D
# From Layout 2 on.
_GUILD_WHARF_MANAGER = 0xA9
# The taxes in silver the holder of the region collects, 0 without a siege.
_SIEGE_TAX_RANGE = {
    "min_siege_tax": 0x99,
    "max_siege_tax": 0xA1,
}


# Unconfirmed fields, kept on the record for search and CSV export. Head
# fields are unknown_<offset>, tail fields unknown_tail_<offset> (relative to
# the tail start), both by their Layout 2 offset. Spans that are zero in every
# record are not kept.
_HEAD_UNKNOWNS = UnknownFields(u8=(0x16,))
_TAIL_UNKNOWNS = UnknownFields(
    u8=(0x46, 0x86, 0x88),
    i64=(0x89, 0x91),
)

# CppEnums.RegionType from global_define_cpp_enum.luac, without the
# "eRegionType_" prefix. The file also uses 7 and 8, which no client enum
# names (see the format doc's In-Game Checks).
REGION_TYPE_NAMES: tuple[str, ...] = (
    "MinorTown", "MainTown", "Hunting", "Siege", "Fortress", "CastleInSiege", "Arena",
)

# CppEnums.VillageSiegeType, without the "eVillageSiegeType_" prefix. The
# value 7 (_Count) marks a region with no node war.
NODE_WAR_DAY_NAMES: tuple[str, ...] = (
    "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
)

_Read = Callable[[bytes, int], object]


@dataclass(frozen=True)
class _Block:
    """Where one head or tail of a record holds each Layout 2 offset."""

    start: int
    spans: tuple[Span, ...]
    # The Layout 2 offset the block's counted list sits before, and the bytes its items take.
    list_at: int = 0
    list_bytes: int = 0

    def find(self, offset: int) -> int | None:
        """File offset of the Layout 2 `offset`, or None when the layout lacks the field."""
        pos = moved(self.spans, offset)
        if pos is None:
            return None
        return self.start + pos + (self.list_bytes if offset >= self.list_at else 0)

    def at(self, offset: int) -> int:
        """File offset of a field every layout has."""
        pos = self.find(offset)
        if pos is None:
            raise LookupError(f"regioninfo.bss layout has no field at +0x{offset:02X}")
        return pos


def _list(data: bytes, pos: int, item_size: int, end: int) -> tuple[int, int]:
    """Count and end offset of the u32-counted list at `pos`."""
    count = u32(data, pos)
    list_end = pos + 4 + item_size * count
    if list_end > end:
        raise ValueError(f"regioninfo.bss list at 0x{pos:X} runs past the records")
    return count, list_end


def _floats(data: bytes, offset: int, count: int) -> list[float]:
    return list(struct.unpack_from(f"<{count}f", data, offset))


def _u32s(data: bytes, offset: int, count: int) -> list[int]:
    return list(struct.unpack_from(f"<{count}I", data, offset))


def _i64(data: bytes, offset: int) -> int:
    return _I64.unpack_from(data, offset)[0]


_NO_LIMITS: dict = {
    "siege_ap_limit": None,
    "siege_dr_limit": None,
    "siege_evasion_limit": None,
    "siege_accuracy_limit": None,
    "siege_evasion_rate_limit": None,
    "siege_accuracy_rate_limit": None,
    "siege_horse_ap_limit": None,
    "siege_ship_ap_limit": None,
    "siege_special_evasion_limit": None,
    "siege_dr_rate_limit": None,
    "siege_resistance_limits": None,
}


def _siege_fields(data: bytes, tail: _Block) -> dict:
    """Max participants and node war stat limits.

    Regions without node war store FLT_MAX, INT32_MAX or other filler in the
    limit fields (`+0x4D` holds 658), so their limits are None.
    """
    max_participants = u16(data, tail.at(_MAX_PARTICIPANTS))
    if not max_participants:
        return {"max_participants": 0, **_NO_LIMITS}
    return {
        "max_participants": max_participants,
        "siege_ap_limit": f32(data, tail.at(_SIEGE_AP_LIMIT)),
        "siege_dr_limit": f32(data, tail.at(_SIEGE_DR_LIMIT)),
        "siege_evasion_limit": f32(data, tail.at(_SIEGE_EVASION_LIMIT)),
        "siege_accuracy_limit": f32(data, tail.at(_SIEGE_ACCURACY_LIMIT)),
        "siege_evasion_rate_limit": u32(data, tail.at(_SIEGE_EVASION_RATE_LIMIT)),
        "siege_accuracy_rate_limit": u32(data, tail.at(_SIEGE_ACCURACY_RATE_LIMIT)),
        "siege_horse_ap_limit": f32(data, tail.at(_SIEGE_HORSE_AP_LIMIT)),
        "siege_ship_ap_limit": f32(data, tail.at(_SIEGE_SHIP_AP_LIMIT)),
        "siege_special_evasion_limit": u32(data, tail.at(_SIEGE_SPECIAL_EVASION_LIMIT)),
        "siege_dr_rate_limit": u32(data, tail.at(_SIEGE_DR_RATE_LIMIT)),
        "siege_resistance_limits": _u32s(data, tail.at(_SIEGE_RESISTANCE_LIMITS), _RESISTANCE_COUNT),
    }


def _color(data: bytes, head: _Block) -> str:
    """The region colour as `rrggbb` hex."""
    return bytes(data[head.at(o)] for o in (_COLOR_RED, _COLOR_GREEN, _COLOR_BLUE)).hex()


def _named_head_fields(data: bytes, head: _Block, npc_key: Callable[[bytes, int], int]) -> dict:
    """The confirmed head fields that `_parse_record` does not read itself."""
    fields: dict = {name: data[head.at(o)] for name, o in _HEAD_U8.items()}
    fields.update({name: u16(data, head.at(o)) for name, o in _HEAD_U16.items()})
    fields.update({name: npc_key(data, head.at(o)) for name, o in _HEAD_NPC_KEYS.items()})
    fields.update({name: u32(data, head.at(o)) for name, o in _HEAD_U32.items()})
    fields.update({name: f32(data, head.at(o)) for name, o in _HEAD_F32.items()})
    fields["select_weather_time"] = _I32.unpack_from(data, head.at(_SELECT_WEATHER_TIME))[0]
    fields.update({
        name: _floats(data, head.at(o), _POSITION_SIZE) for name, o in _HEAD_POSITIONS.items()
    })
    return fields


def _named_tail_fields(data: bytes, tail: _Block) -> dict:
    """The confirmed tail fields that neither `_parse_record` nor `_siege_fields` reads."""
    return {
        "is_challenge_siege": data[tail.at(_IS_CHALLENGE_SIEGE)],
        "min_participants": u16(data, tail.at(_MIN_PARTICIPANTS)),
        "text_no": u32(data, tail.at(_TEXT_NO)),
        "is_world_boss_reward": data[tail.at(_IS_WORLD_BOSS_REWARD)],
        "is_premium_character_possible_region": data[tail.at(_IS_PREMIUM_CHARACTER_POSSIBLE_REGION)],
        "siege_volunteer_limit": u16(data, tail.at(_SIEGE_VOLUNTEER_LIMIT)),
        "siege_option_type": data[tail.at(_SIEGE_OPTION_TYPE)],
        "is_pve_arena_zone": data[tail.at(_IS_PVE_ARENA_ZONE)],
        "village_siege_score": u32(data, tail.at(_VILLAGE_SIEGE_SCORE)),
        "instance_map_key": u16(data, tail.at(_INSTANCE_MAP_KEY)),
        **{name: _floats(data, tail.at(o), _POSITION_SIZE) for name, o in _TAIL_POSITIONS.items()},
    }


def _siege_tax_range(data: bytes, tail: _Block) -> dict:
    """The lowest and highest siege tax of the region, None on a layout without them."""
    positions = {name: tail.find(offset) for name, offset in _SIEGE_TAX_RANGE.items()}
    return {name: None if pos is None else _i64(data, pos) for name, pos in positions.items()}


def _unknown_reads(layout: UnknownFields) -> Iterator[tuple[int, _Read]]:
    """Each unconfirmed field's offset and reader, grouped by type."""
    yield from ((o, u8) for o in layout.u8)
    yield from ((o, u16) for o in layout.u16)
    yield from ((o, u32) for o in layout.u32)
    yield from ((o, _i64) for o in layout.i64)
    yield from ((o, f32) for o in layout.f32)
    yield from ((o, partial(_floats, count=n)) for o, n in layout.f32_arrays.items())
    yield from ((o, partial(_u32s, count=n)) for o, n in layout.u32_arrays.items())


def _unknown_fields(data: bytes, block: _Block, layout: UnknownFields, prefix: str) -> dict:
    """The unconfirmed fields the block holds, named `<prefix><Layout 2 offset>`."""
    fields: dict = {}
    for offset, read in _unknown_reads(layout):
        pos = block.find(offset)
        if pos is not None:
            fields[f"{prefix}{offset:02x}"] = read(data, pos)
    return fields


def _extra_fields(data: bytes, start: int, extras: UnknownFields, prefix: str) -> dict:
    """Fields only this layout has, named `<prefix><offset from start>`."""
    return {f"{prefix}{offset:02x}": read(data, start + offset) for offset, read in _unknown_reads(extras)}


def _tail_list(data: bytes, tail: int, end: int) -> list[int]:
    """Layout 1's u64-counted region keys at tail +0x31."""
    count = u64(data, tail + TAIL_LIST_COUNT)
    if tail + TAIL_LIST + _KEY_SIZE * count > end:
        raise ValueError(f"regioninfo.bss list at 0x{tail + TAIL_LIST_COUNT:X} runs past the records")
    return list(struct.unpack_from(f"<{count}H", data, tail + TAIL_LIST))


def _music_fields(data: bytes, start: int) -> dict:
    """Layout 1's BankNo_* and MusicIdx_* columns of Region_Table, `MUSIC_SLOTS` in file order."""
    slots = len(MUSIC_SLOTS)
    return {
        "bank_no_environment": u32(data, start),
        "bank_nos": _u32s(data, start + _U32_SIZE, slots),
        "music_indexes": _u32s(data, start + _U32_SIZE * (1 + slots), slots),
        "unknown_14c": data[start + _U32_SIZE * (1 + 2 * slots)],
    }


def _layout_fields(data: bytes, layout: RegionLayout, head: _Block, tail: _Block, tail_list: list[int]) -> dict:
    """The fields only this layout stores; empty for Layout 2."""
    after_list = head.start + head.list_bytes
    extras = _extra_fields(data, after_list, layout.head_extras, layout.head_extras_prefix)
    if not layout.has_tail_list:
        return extras
    list_end = tail.start + TAIL_LIST + tail.list_bytes
    return {
        **extras,
        **_music_fields(data, after_list + MUSIC),
        "siege_node_link_region_keys": tail_list,
        "siege_occupy_guild_war": data[list_end + _SIEGE_OCCUPY_GUILD_WAR],
        "siege_guild_total_cost": f32(data, list_end + _SIEGE_GUILD_TOTAL_COST),
    }


def _head_block(data: bytes, start: int, end: int, layout: RegionLayout) -> _Block:
    """The head at `start`, with the bytes its position list takes."""
    fixed = _Block(start, layout.head_spans)
    count_at = fixed.at(_HEAD_LIST_COUNT)
    if count_at + _U32_SIZE > end:
        raise ValueError(f"regioninfo.bss record at 0x{start:X} runs past the records")
    _, list_end = _list(data, count_at, _VECTOR_SIZE, end)
    return replace(fixed, list_at=_HEAD_LIST, list_bytes=list_end - count_at - _U32_SIZE)


def _parse_record(
    data: bytes, start: int, end: int, strings: list[str], layout: RegionLayout,
) -> tuple[dict, int]:
    """One record and the offset right after it."""
    head = _head_block(data, start, end, layout)
    head_end = start + layout.head_size + head.list_bytes
    key_count, keys_end = _list(data, head_end, _KEY_SIZE, end)
    vector_count, vectors_end = _list(data, keys_end, _VECTOR_SIZE, end)
    tail_list = _tail_list(data, vectors_end, end) if layout.has_tail_list else []
    list_bytes = _KEY_SIZE * len(tail_list)
    record_end = vectors_end + layout.tail_size + list_bytes
    if record_end > end:
        raise ValueError(f"regioninfo.bss record at 0x{start:X} runs past the records")

    tail = _Block(vectors_end, layout.tail_spans, TAIL_LIST, list_bytes)
    wharf_manager = tail.find(_GUILD_WHARF_MANAGER)
    npc_key = u32 if layout.has_u32_npc_keys else u16
    record = {
        "region_key": u16(data, head.at(0)),
        "name_kr": string_at(strings, u32(data, head.at(_NAME_INDEX))),
        "region_type": data[head.at(_REGION_TYPE)],
        "node_war_day": u32(data, head.at(_NODE_WAR_DAY)),
        "is_desert": data[head.at(_IS_DESERT)],
        "territory_key": u16(data, head.at(_TERRITORY_KEY)),
        "capital_region_key": u16(data, head.at(_CAPITAL_REGION_KEY)),
        "region_group_key": u16(data, head.at(_REGION_GROUP_KEY)),
        "node_key": u32(data, head.at(_NODE_KEY)),
        "guild_wharf_manager_key": None if wharf_manager is None else npc_key(data, wharf_manager),
        **_siege_fields(data, tail),
        "color": _color(data, head),
        "return_position_name": string_at(strings, u32(data, head.at(_RETURN_POSITION_NAME_INDEX))),
        **_named_head_fields(data, head, npc_key),
        **_named_tail_fields(data, tail),
        **_siege_tax_range(data, tail),
        **_unknown_fields(data, head, _HEAD_UNKNOWNS, "unknown_"),
        "pc_delivery_region_keys": list(struct.unpack_from(f"<{key_count}H", data, head_end + _U32_SIZE)),
        "unknown_d2_vectors": [
            _floats(data, keys_end + 4 + i * _VECTOR_SIZE, 3) for i in range(vector_count)
        ],
        **_unknown_fields(data, tail, _TAIL_UNKNOWNS, "unknown_tail_"),
        **_layout_fields(data, layout, head, tail, tail_list),
    }
    return record, record_end


def _parse_records(data: bytes, layout: RegionLayout) -> list[dict]:
    strings = read_string_table(data)
    end = string_table_start(data)
    pos = _HEADER_SIZE
    records: list[dict] = []
    for _ in range(u32(data, 4)):
        record, pos = _parse_record(data, pos, end, strings, layout)
        records.append(record)

    check_rows_end(data, pos, "regioninfo.bss records")
    return records


def parse_regioninfo_records(data: bytes) -> list[dict]:
    """Every region in file order, read with the first layout (in client order)
    whose walk ends where the string table starts.

    Layout 1 records have no `guild_wharf_manager_key` (None) and add
    `bank_no_environment`, `bank_nos`, `music_indexes`, `siege_node_link_region_keys`,
    `siege_occupy_guild_war` and `siege_guild_total_cost`. Raises ValueError on a bad magic, or when no
    layout fits: then every field is suspect.
    """
    check_pabr(data, FILE_NAME)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_records(data, layout))
