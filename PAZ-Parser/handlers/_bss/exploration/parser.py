"""`exploration.bss`: the worldmap node table.

    PABR | u32 count | count x (head + 6 counted u32 lists + u32 0)
    | [footer (u32 count + 6-byte rows)] | string table | u32 string_table_start | u32 0

The head keeps its field order on every client from 1280 on. The seven layouts
differ in the number and width of its character keys and drop keys and in two
u16 fields that came and went (`_head()`). Layouts 3 and 6 have heads of the
same size, so a layout also has to read `world_map_object_file_index` as 2 on
every node. A file is read with the first layout, in client order, that does
and whose walk ends where the string table starts.

Records tile the file exactly, so they are walked, not searched for. Node names
come from LOC type 29 keyed by `node_key`; the string table holds the Korean
source names. Full layout in docs/file-formats/bss/exploration_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _bwp.waypoint.parser import is_waypoint_graph, neighbours, parse_waypoint_graph
from _common.binary import u32
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_pabr, check_rows_end, read_string_table, string_at


FILE_NAME = "exploration.bss"
# Six counted lists and a u32 that is 0 on every node, read as an empty list.
_LIST_COUNT = 7
# List 0 holds contents group key hashes, lists 1 to 5 knowledge entry IDs.
_KNOWLEDGE_LISTS = range(1, 6)
_FOOTER_ROW_SIZE = 6
# `world_map_object_file_index` of every node.
_WORLD_MAP_OBJECT_FILE = 2


@dataclass(frozen=True)
class HeadLayout:
    """One documented Node Head shape and file tail. `number` is its Layout N in the doc."""

    number: int
    fields: tuple[tuple[str, str], ...]
    has_footer: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def record(self) -> struct.Struct:
        return struct.Struct("<" + "".join(code for _name, code in self.fields))


def _head(
    character_key: str,
    drop_key: str,
    *,
    has_third_character: bool = False,
    has_unknown_15: bool = True,
    has_support_point: bool = False,
) -> tuple[tuple[str, str], ...]:
    """The head's fields in file order, each with its struct code."""
    return (
        ("node_key", "I"),
        ("enabled", "B"),
        ("node_kind", "B"),
        ("node_key_dup", "I"),
        ("name_index", "I"),
        ("max_level", "H"),
        ("has_contribution_cost", "B"),
        ("is_auto_discovery", "B"),
        ("is_main", "B"),
        ("minor_siege_region_key", "H"),
        *((("unknown_15", "H"),) if has_unknown_15 else ()),
        ("discovery_drop_key", drop_key),
        ("investment_drop_key", drop_key),
        ("radius", "f"),
        ("radius_squared", "f"),
        ("description_index", "I"),
        ("manager_id", character_key),
        ("representative_id", character_key),
        *((("unknown_2b", character_key),) if has_third_character else ()),
        ("decoration_static_key", "H"),
        ("world_map_object_file_index", "I"),
        ("expose_range", "B"),
        ("fog_calc_size", "I"),
        ("need_items", "36s"),
        ("contribution", "H"),
        *((("need_support_point", "H"),) if has_support_point else ()),
        ("need_money", "q"),
        ("resurrection_x", "f"),
        ("resurrection_y", "f"),
        ("resurrection_z", "f"),
        ("is_sub_node", "B"),
    )


# Newest first.
LAYOUTS = (
    HeadLayout(7, _head("I", "I"), True, (ClientRange(WIDE_KEY_CLIENT),)),
    HeadLayout(6, _head("H", "I"), True, (ClientRange(2726, LAST_NARROW_KEY_CLIENT),)),
    HeadLayout(5, _head("H", "H"), True, (ClientRange(2583, 2717),)),
    HeadLayout(4, _head("H", "H", has_support_point=True), True, (ClientRange(2553, 2575),)),
    HeadLayout(
        3, _head("H", "H", has_third_character=True, has_support_point=True), True, (ClientRange(2130, 2545),)
    ),
    HeadLayout(
        2,
        _head("H", "H", has_third_character=True, has_unknown_15=False, has_support_point=True),
        False,
        (ClientRange(1351, 2122),),
    ),
    HeadLayout(
        1, _head("H", "H", has_unknown_15=False, has_support_point=True), False, (ClientRange(1280, 1348),)
    ),
)

# The head fields a record keeps.
_RECORD_FIELDS = (
    "node_key",
    "enabled",
    "node_kind",
    "is_sub_node",
    "is_auto_discovery",
    "minor_siege_region_key",
    "contribution",
    "manager_id",
    "representative_id",
    "radius",
)

# CppEnums.ExplorationNodeType from global_define_cpp_enum.luac, without the
# "eExplorationNodeType_" prefix and in the client's spelling.
NODE_KIND_NAMES: tuple[str, ...] = (
    "Normal", "Viliage", "City", "Gate", "Farm", "Trade", "Collect", "Quarry",
    "Logging", "Dangerous", "Finance", "FishTrap", "MinorFinance", "MonopolyFarm",
    "Craft", "Excavation",
)


def _count_at(data: bytes, pos: int, what: str) -> int:
    if pos + 4 > len(data):
        raise ValueError(f"{FILE_NAME} {what} at 0x{pos:X} runs past the end of the file")
    return u32(data, pos)


def _read_lists(data: bytes, pos: int) -> tuple[list[list[int]], int]:
    lists: list[list[int]] = []
    for _ in range(_LIST_COUNT):
        count = _count_at(data, pos, "list")
        end = pos + 4 + 4 * count
        if end > len(data):
            raise ValueError(f"{FILE_NAME} list at 0x{pos:X} runs past the end of the file")
        lists.append(list(struct.unpack_from(f"<{count}I", data, pos + 4)))
        pos = end
    return lists, pos


def _read_record(
    data: bytes, pos: int, strings: list[str], names: tuple[str, ...], head: struct.Struct
) -> tuple[dict, int]:
    """The node whose head starts at `pos`, and where its lists end."""
    if pos + head.size > len(data):
        raise ValueError(f"{FILE_NAME} node at 0x{pos:X} runs past the end of the file")
    fields = dict(zip(names, head.unpack_from(data, pos)))
    file_index = fields["world_map_object_file_index"]
    if file_index != _WORLD_MAP_OBJECT_FILE:
        raise ValueError(f"{FILE_NAME} node at 0x{pos:X} has object file {file_index}, not {_WORLD_MAP_OBJECT_FILE}")
    lists, end = _read_lists(data, pos + head.size)
    record = {
        **{name: fields[name] for name in _RECORD_FIELDS},
        "name_kr": string_at(strings, fields["name_index"]),
        "contents_group_hashes": lists[0],
        "knowledge_ids": [key for index in _KNOWLEDGE_LISTS for key in lists[index]],
    }
    return record, end


def _parse_layout(data: bytes, strings: list[str], layout: HeadLayout) -> list[dict]:
    head = layout.record
    names = tuple(name for name, _code in layout.fields)
    pos = HEADER_SIZE
    records: list[dict] = []
    for _ in range(u32(data, 4)):
        record, pos = _read_record(data, pos, strings, names, head)
        records.append(record)

    if layout.has_footer:
        pos += 4 + _FOOTER_ROW_SIZE * _count_at(data, pos, "footer")
    check_rows_end(data, pos, f"{FILE_NAME} records")
    return records


def parse_exploration_records(data: bytes) -> list[dict]:
    """Every node in file order.

    Raises ValueError on a bad magic, or when no layout's walk ends where the
    string table starts: then the layout has changed and every field is suspect.
    """
    check_pabr(data, FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _parse_layout(data, strings, layout))


def is_sea_node(record: dict) -> bool:
    """A node of the open sea: a Normal main node with no contribution cost.

    On client 3464 these are the 51 Margoria, Ross Sea, Vadabin and Juur Sea
    nodes (keys 1400 to 1452), Tiamat Sea and Oceanus Sea, and Red Battlefield
    and Pit of the Undying, which have no worldmap links.
    """
    return record["node_kind"] == 0 and not record["is_sub_node"] and record["contribution"] == 0


def build_map_node_index(exploration: bytes, worldmap: bytes) -> dict[int, tuple[int, ...]]:
    """The `MAP_NODE` index: each enabled node key to (node_kind, x, z, is_sub_node, is_sea).

    The position is the node's waypoint in `mapdata_realexplore2.bwp`, in
    whole world cm; a sub-node has its own there, while its `exploration.bss`
    resurrection point repeats its parent's. `is_sea` is `is_sea_node()`. Nodes without
    a waypoint are left out, and so are nodes with no exploration radius: the
    game cannot find them (on client 3464 only Duvencrune 1651, a second
    Duvencrune far off the map). An unreadable graph yields an empty index.
    """
    if not is_waypoint_graph(worldmap):
        return {}
    waypoints = {waypoint.key: waypoint for waypoint in parse_waypoint_graph(worldmap).waypoints}
    index: dict[int, tuple[int, ...]] = {}
    for record in parse_exploration_records(exploration):
        waypoint = waypoints.get(record["node_key"])
        if record["enabled"] and record["radius"] > 0 and waypoint is not None:
            index[record["node_key"]] = (
                record["node_kind"],
                round(waypoint.x),
                round(waypoint.z),
                record["is_sub_node"],
                int(is_sea_node(record)),
            )
    return index


def build_node_name_kr_index(exploration: bytes) -> dict[int, str]:
    """The `NODE_NAME_KR` index: each node key to its Korean source name, the fallback for LOC type 29."""
    return {
        record["node_key"]: record["name_kr"]
        for record in parse_exploration_records(exploration)
        if record["name_kr"]
    }


def build_node_parent_index(exploration: bytes, worldmap: bytes) -> dict[int, int]:
    """The `NODE_PARENT` index: each sub-node key to the node it hangs off.

    A sub-node (Mining, an investment bank, a fish drying yard) links to its
    parent alone in `mapdata_realexplore2.bwp`; sub-nodes with no link or
    several are left out. An unreadable graph yields an empty index.
    """
    if not is_waypoint_graph(worldmap):
        return {}
    links = neighbours(parse_waypoint_graph(worldmap))
    sub_nodes = [
        record["node_key"]
        for record in parse_exploration_records(exploration)
        if record["is_sub_node"]
    ]
    return {
        key: next(iter(links[key]))
        for key in sub_nodes
        if len(links.get(key, frozenset())) == 1
    }
