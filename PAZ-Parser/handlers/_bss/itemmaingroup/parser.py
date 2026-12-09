"""`itemmaingroup.bss`: item main groups, each a list of `itemsubgroup.dbss` subgroups.

    PABR | u32 count | count x group | string table | u32 string_table_start | u32 0

    group: u32 group_id | u8 do_select_only_one | 8 zero bytes
           | i32 refresh_start_hour | 8 zero bytes | u32 entry_count
           | entry_count x entry
    entry: u32 unknown_00 (always 0) | u32 condition_ref | u32 subgroup_key

`condition_ref` indexes the string table; string 0 is empty (no condition).
Layout 3 (client 3537 on) stores `subgroup_key` as a u32, a 12-byte entry;
Layout 2 (clients 2726 to 3483) as a u16, a 10-byte entry. A file is read with
the first layout, in client order, whose groups end where the string table
starts. Layout 1 (clients 805 to 2717) is not read. Full layout in
docs/file-formats/bss/itemmaingroup_bss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Mapping
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, client_order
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
_GROUP_HEAD_SIZE = 29
_DO_SELECT_ONLY_ONE = 0x04
_ENTRY_COUNT = 0x19


@dataclass(frozen=True)
class GroupLayout:
    """One documented Entry shape; `number` is its Layout N in the doc."""

    number: int
    # Skips unknown_00, then condition_ref and subgroup_key.
    entry: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs); they only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 3537 widened subgroup_key from u16 to u32.
LAYOUTS = (
    GroupLayout(3, struct.Struct("<4xII"), (ClientRange(3537),)),
    GroupLayout(2, struct.Struct("<4xIH"), (ClientRange(2726, 3483),)),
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
    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return _read_groups(data, end, strings, layout)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{_FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def _read_groups(data: bytes, end: int, strings: list[str], layout: GroupLayout) -> list[ItemMainGroup]:
    """Every group under `layout`. Raises ValueError where the layout breaks."""
    entry_size = layout.entry.size
    pos = HEADER_SIZE
    groups: list[ItemMainGroup] = []
    for _ in range(u32(data, 4)):
        if pos + _GROUP_HEAD_SIZE > end:
            raise ValueError(f"{_FILE_NAME} group at 0x{pos:X} runs into the string table")
        group_id = u32(data, pos)
        do_select_only_one = data[pos + _DO_SELECT_ONLY_ONE] != 0
        entry_count = u32(data, pos + _ENTRY_COUNT)
        first = pos + _GROUP_HEAD_SIZE
        pos = first + entry_count * entry_size
        if pos > end:
            raise ValueError(f"{_FILE_NAME} group {group_id} holds {entry_count:,} entries, more than fit")
        groups.append(ItemMainGroup(group_id, do_select_only_one, tuple(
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
