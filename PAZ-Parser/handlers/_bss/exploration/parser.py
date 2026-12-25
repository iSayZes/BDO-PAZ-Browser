"""`exploration.bss`: the worldmap node table.

    PABR | u32 count | count x (head + 7 counted u32 lists)
    | [footer (u32 count + 6-byte rows)] | string table | u32 string_table_start | u32 0

Layout 3 (client 3561 on) has a 121-byte head and the footer. Its
`manager_id` and `representative_id` are u32. On Layout 2 (clients 2130 to
3537) and Layout 1 they are u16, which makes the Layout 2 head 117 bytes.
Layout 1 (clients 1351 to 2122) has a 115-byte head with narrower fields before
`radius` and no footer, so the same fields sit at other offsets. A file is
read with the first layout, in client order, whose walk ends where the
string table starts.

Records tile the file exactly, so they are walked, not searched for. Node names
come from LOC type 29 keyed by `node_key`; the string table holds the Korean
source names. Full layout in docs/file-formats/bss/exploration_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _bwp.waypoint.parser import is_waypoint_graph, neighbours, parse_waypoint_graph
from _common.binary import u16, u32
from _common.character_key import LAST_NARROW_KEY_CLIENT, WIDE_KEY_CLIENT
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import HEADER_SIZE, check_pabr, check_rows_end, read_string_table, string_at


FILE_NAME = "exploration.bss"
_LIST_COUNT = 7
# Lists 1 to 5 hold knowledge entry IDs; list 0 is a region hash, list 6 empty.
_KNOWLEDGE_LISTS = range(1, 6)
_FOOTER_ROW_SIZE = 6

# Head field offsets both layouts share.
_ENABLED = 0x04
_NODE_KIND = 0x05
_NAME_INDEX = 0x0A


@dataclass(frozen=True)
class HeadLayout:
    """One documented Node Head shape and file tail. `number` is its Layout N in the doc."""

    number: int
    head_size: int
    radius: int
    owner_ids: int
    contribution: int
    is_sub_node: int
    has_footer: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    # manager_id and representative_id, both at `owner_ids`.
    owners: struct.Struct = struct.Struct("<HH")


# Newest first. Client 3561 widened the two character IDs to u32. Client 2130
# widened sub_key and sub_key_copy to u32, added
# grind_zone and grind_tier, dropped unknown_29 and added the footer.
LAYOUTS = (
    HeadLayout(3, 121, 0x1F, 0x2B, 0x62, 0x78, True, (ClientRange(WIDE_KEY_CLIENT),), struct.Struct("<II")),
    HeadLayout(2, 117, 0x1F, 0x2B, 0x5E, 0x74, True, (ClientRange(2130, LAST_NARROW_KEY_CLIENT),)),
    HeadLayout(1, 115, 0x19, 0x25, 0x5A, 0x72, False, (ClientRange(1351, 2122),)),
)

# CppEnums.ExplorationNodeType from global_define_cpp_enum.luac, without the
# "eExplorationNodeType_" prefix and in the client's spelling.
NODE_KIND_NAMES: tuple[str, ...] = (
    "Normal", "Viliage", "City", "Gate", "Farm", "Trade", "Collect", "Quarry",
    "Logging", "Dangerous", "Finance", "FishTrap", "MinorFinance", "MonopolyFarm",
    "Craft", "Excavation",
)


def _read_lists(data: bytes, pos: int) -> tuple[list[list[int]], int]:
    lists: list[list[int]] = []
    for _ in range(_LIST_COUNT):
        count = u32(data, pos)
        end = pos + 4 + 4 * count
        if end > len(data):
            raise ValueError(f"{FILE_NAME} list at 0x{pos:X} runs past the end of the file")
        lists.append(list(struct.unpack_from(f"<{count}I", data, pos + 4)))
        pos = end
    return lists, pos


def _read_record(data: bytes, head: int, strings: list[str], layout: HeadLayout) -> tuple[dict, int]:
    """The node whose head starts at `head`, and where its lists end."""
    lists, end = _read_lists(data, head + layout.head_size)
    manager_id, representative_id = layout.owners.unpack_from(data, head + layout.owner_ids)
    record = {
        "node_key": u16(data, head),
        "enabled": data[head + _ENABLED],
        "node_kind": data[head + _NODE_KIND],
        "name_kr": string_at(strings, u16(data, head + _NAME_INDEX)),
        "is_sub_node": data[head + layout.is_sub_node],
        "contribution": data[head + layout.contribution],
        "manager_id": manager_id,
        "representative_id": representative_id,
        "radius": struct.unpack_from("<f", data, head + layout.radius)[0],
        "knowledge_ids": [key for index in _KNOWLEDGE_LISTS for key in lists[index]],
    }
    return record, end


def _parse_layout(data: bytes, strings: list[str], layout: HeadLayout) -> list[dict]:
    pos = HEADER_SIZE
    records: list[dict] = []
    for _ in range(u32(data, 4)):
        record, pos = _read_record(data, pos, strings, layout)
        records.append(record)

    if layout.has_footer:
        pos += 4 + _FOOTER_ROW_SIZE * u32(data, pos)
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
    position repeats its parent's. `is_sea` is `is_sea_node()`. Nodes without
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
