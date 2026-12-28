"""Layout 1 read back from a small built file."""

from __future__ import annotations

import struct

from .parser import parse_regioninfo_records


def _layout_1_file(head_positions: int = 0) -> bytes:
    """A PABR file with one Layout 1 record (two tail list keys) and an empty string table.

    `head_positions` is how many positions the head's own list holds, none in the game's files.
    """
    head = bytearray(361)
    struct.pack_into("<H", head, 0x00, 7)  # region_key
    struct.pack_into("<H", head, 0x6E, 42)  # node_key, Layout 2 +0x6F
    struct.pack_into("<37I", head, 0xB8, *range(1, 38))  # bank_no_environment, bank_nos, music_indexes
    head[0x14C] = 1  # unknown_14c
    struct.pack_into("<BH", head, 0x1C, 3, 400)  # village_tax_level, village_tax_rate, Layout 2 +0x1D
    struct.pack_into("<f", head, 0x98, 45.0)  # temperature, Layout 2 +0x99
    struct.pack_into("<I", head, 0x150, 99)  # warehouse_npc_key, Layout 2 +0xB9
    head[0x168] = 1  # is_free_revival_area, Layout 2 +0xD1
    lists = struct.pack("<IHI", 1, 7, 0)  # pc_delivery_region_keys [7], no vectors
    tail = bytearray(139 + 4)
    struct.pack_into("<Hf", tail, 0x03, 30, 245.0)  # max_participants, siege_ap_limit
    struct.pack_into("<6f", tail, 0x19, 1, 2, 3, 4, 5, 6)  # escape_point, revive_point
    struct.pack_into("<Q2H", tail, 0x31, 2, 3, 4)  # siege_node_link_region_keys [3, 4]
    after_list = 0x39 + 4
    struct.pack_into("<Bf", tail, after_list + 0x0C, 1, 1000.0)
    struct.pack_into("<I", tail, after_list + 0x19, 70000)  # siege_dr_rate_limit, Layout 2 +0x4D
    struct.pack_into("<H", tail, after_list + 0x17, 151)  # instance_map_key, Layout 2 +0x4B
    struct.pack_into("<3f", tail, after_list + 0x3A, 7, 8, 9)  # town_point, Layout 2 +0x6E
    struct.pack_into("<I", head, 0x8E, head_positions)  # unknown_8f, Layout 2 +0x8F
    head[0x92:0x92] = bytes(12 * head_positions)
    records = b"PABR" + struct.pack("<I", 1) + head + lists + tail
    return records + bytes(4) + struct.pack("<2I", len(records), 0)


def test_the_head_position_list_moves_the_fields_after_it() -> None:
    (record,) = parse_regioninfo_records(_layout_1_file(head_positions=2))
    assert (record["node_key"], record["temperature"], record["warehouse_npc_key"]) == (42, 45.0, 99)
    assert record["bank_no_environment"] == 1 and record["pc_delivery_region_keys"] == [7]


def test_layout_1_fields_keep_their_layout_2_names() -> None:
    (record,) = parse_regioninfo_records(_layout_1_file())
    assert (record["region_key"], record["node_key"], record["is_free_revival_area"]) == (7, 42, 1)
    assert record["warehouse_npc_key"] == 99
    assert (record["village_tax_level"], record["village_tax_rate"], record["temperature"]) == (3, 400, 45.0)
    assert (record["bank_no_environment"], record["unknown_14c"]) == (1, 1)
    assert (record["bank_nos"], record["music_indexes"]) == (list(range(2, 20)), list(range(20, 38)))
    assert record["pc_delivery_region_keys"] == [7]
    assert record["siege_node_link_region_keys"] == [3, 4]
    assert (record["siege_occupy_guild_war"], record["siege_guild_total_cost"]) == (1, 1000.0)
    assert (record["max_participants"], record["siege_ap_limit"], record["siege_dr_rate_limit"]) == (30, 245.0, 70000)
    assert (record["escape_point"], record["revive_point"]) == ([1, 2, 3], [4, 5, 6])
    assert (record["town_point"], record["instance_map_key"]) == ([7, 8, 9], 151)
    assert record["guild_wharf_manager_key"] is None
    assert "unknown_16" not in record and "unknown_tail_86" not in record
    assert (record["min_siege_tax"], record["max_siege_tax"]) == (None, None)
