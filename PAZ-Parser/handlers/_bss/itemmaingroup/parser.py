"""`itemmaingroup.bss`: item main groups, each a list of `itemsubgroup.dbss` subgroups.

    PABR | u32 count | count x group | string table | u32 string_table_start | u32 0

    group: u32 group_id | u8 do_select_only_one | i64 plant_craft_result_count
           | i32 refresh_start_hour | i64 refresh_interval | u32 entry_count
           | entry_count x entry
    entry: u32 select_rate | u32 condition_ref | u32 subgroup_key

`plant_craft_result_count`, `refresh_interval` and `select_rate` are 0 on every client.

`condition_ref` indexes the string table. String 0 is empty (no condition).
Layout 3 (client 3537 on) stores `subgroup_key` as a u32, a 12-byte entry.
Layout 2 (clients 2726 to 3483) stores it as a u16, a 10-byte entry.
Layout 1 (clients 805 to 2717) also stores `group_id` as a u16, a 27-byte
group head. A file is read with the first layout, in client order, whose
groups end where the string table starts. Full layout in
docs/file-formats/bss/itemmaingroup_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Mapping
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import (
    HEADER_SIZE,
    check_rows_end,
    checked_string_table_start,
    read_string_table,
)
from _dbss.itemsubgroup.parser import ItemSubgroup

_FILE_NAME = "itemmaingroup.bss"
# PAZ path for links from tables that store a group ID (`characterfunction.dbss`).
ITEMMAINGROUP_PATH = f"gamecommondata/binary/{_FILE_NAME}"
# group_id, do_select_only_one, then entry_count. Skips
# plant_craft_result_count, refresh_start_hour and refresh_interval.
_WIDE_HEAD = struct.Struct("<IB8x4x8xI")
_NARROW_HEAD = struct.Struct("<HB8x4x8xI")


@dataclass(frozen=True)
class GroupLayout:
    """One documented Group and Entry shape. `number` is its Layout N in the doc."""

    number: int
    # Reads group_id, do_select_only_one and entry_count.
    head: struct.Struct
    # Skips select_rate, then condition_ref and subgroup_key.
    entry: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2726 widened group_id from u16 to u32, client 3537
# subgroup_key.
LAYOUTS = (
    GroupLayout(3, _WIDE_HEAD, struct.Struct("<4xII"), (ClientRange(3537),)),
    GroupLayout(2, _WIDE_HEAD, struct.Struct("<4xIH"), (ClientRange(2726, 3483),)),
    GroupLayout(1, _NARROW_HEAD, struct.Struct("<4xIH"), (ClientRange(805, 2717),)),
)


@dataclass(frozen=True)
class MainGroupEntry:
    subgroup_key: int
    # The condition script that gates the subgroup; empty for none.
    condition: str


@dataclass(frozen=True)
class ItemMainGroup:
    group_id: int
    # Set when the group hands out one of its subgroups instead of all of them.
    do_select_only_one: bool
    entries: tuple[MainGroupEntry, ...]

    @property
    def subgroup_keys(self) -> tuple[int, ...]:
        return tuple(entry.subgroup_key for entry in self.entries)


def group_item_keys(group: ItemMainGroup, subgroups: Mapping[int, ItemSubgroup]) -> list[int]:
    """Items of each distinct subgroup in entry order; a group may list one subgroup twice.

    Subgroups missing from `subgroups` add nothing.
    """
    keys: list[int] = []
    for subgroup_key in dict.fromkeys(group.subgroup_keys):
        subgroup = subgroups.get(subgroup_key)
        if subgroup is not None:
            keys.extend(subgroup.item_keys)
    return keys


def parse_itemmaingroup_records(data: bytes) -> list[ItemMainGroup]:
    """Every group in file order, read with the first layout (in client order) that fits.

    Raises ValueError on a bad magic, or when in no layout every condition
    index is inside the string table and the groups end where it starts.
    """
    end = checked_string_table_start(data, _FILE_NAME)
    strings = read_string_table(data)
    return parse_with_layouts(LAYOUTS, _FILE_NAME, lambda layout: _read_groups(data, end, strings, layout))


def _read_groups(data: bytes, end: int, strings: list[str], layout: GroupLayout) -> list[ItemMainGroup]:
    """Every group under `layout`. Raises ValueError where the layout breaks."""
    entry_size = layout.entry.size
    pos = HEADER_SIZE
    groups: list[ItemMainGroup] = []
    for _ in range(u32(data, 4)):
        if pos + layout.head.size > end:
            raise ValueError(f"{_FILE_NAME} group at 0x{pos:X} runs into the string table")
        group_id, do_select_only_one, entry_count = layout.head.unpack_from(data, pos)
        first = pos + layout.head.size
        pos = first + entry_count * entry_size
        if pos > end:
            raise ValueError(f"{_FILE_NAME} group {group_id} holds {entry_count:,} entries, more than fit")
        groups.append(ItemMainGroup(group_id, do_select_only_one != 0, tuple(
            _read_entry(data, offset, strings, group_id, layout)
            for offset in range(first, pos, entry_size)
        )))
    check_rows_end(data, pos, f"{_FILE_NAME} groups")
    return groups


def _read_entry(
    data: bytes, offset: int, strings: list[str], group_id: int, layout: GroupLayout
) -> MainGroupEntry:
    condition_ref, subgroup_key = layout.entry.unpack_from(data, offset)
    if condition_ref >= len(strings):
        raise ValueError(f"{_FILE_NAME} group {group_id} points at condition {condition_ref}, past the string table")
    return MainGroupEntry(subgroup_key, strings[condition_ref])
