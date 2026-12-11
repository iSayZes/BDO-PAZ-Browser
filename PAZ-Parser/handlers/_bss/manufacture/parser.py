"""`manufacture.bss`: processing recipes, one material set per action and result group.

    PABR | u32 count | count x row | string table | u32 string_table_start | u32 0

    row:      u32 first_item_key | i64 check_time | u32 action_index | i32 success_percent
              | u32 action_hash | u8 installation_type | u32 result_group
              | u32 material_count | material_count x material
    material: u32 item_key | u64 count

That is Layout 2 (client 2726 on). Layout 1 (clients 805 to 2717) stores
`result_group` as a u16. Nothing in the file names its layout, so it is read
with the first layout, in client order, whose rows end where the string table
starts.

`action_index` indexes the string table of action names (`MANUFACTURE_HEAT`)
and `action_hash` is the lookup3 hash of the same name over its ASCII bytes.
`first_item_key` repeats `materials[0].item_key`. The names of `check_time`,
`success_percent` and `installation_type` are the `Manufacture_Table` sheet
columns and the 2016 client's `gc::ManufactureStaticStatus` members. Full
layout in docs/file-formats/bss/manufacture_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_strings import (
    HEADER_SIZE,
    check_rows_end,
    checked_string_table_start,
    read_string_table,
)
from _common.string_hash import ascii_key_hash

_FILE_NAME = "manufacture.bss"
_MATERIAL = struct.Struct("<IQ")


@dataclass(frozen=True)
class RowLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    # first_item_key | check_time | action_index | success_percent | action_hash
    # | installation_type | result_group | material_count
    head: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2726 widened result_group from u16 to u32.
LAYOUTS = (
    RowLayout(2, struct.Struct("<IqIiIBII"), (ClientRange(2726),)),
    RowLayout(1, struct.Struct("<IqIiIBHI"), (ClientRange(805, 2717),)),
)


@dataclass(frozen=True)
class Material:
    item_key: int
    count: int


@dataclass(frozen=True)
class Recipe:
    # The action name the processing window passes to the client, such as `MANUFACTURE_HEAT`.
    action: str
    # An `itemmaingroup.bss` group ID; most are missing from the client's copy of that file.
    result_group: int
    materials: tuple[Material, ...]
    # The `SuccessPercent` sheet column; its scale is an open In-Game Check.
    success_percent: int
    # The `CheckTime` sheet column; 0 on every row of client 1784 and 3474.
    check_time: int
    # `CppEnums.InstallationType`; every row holds `TypeCount`, no installation needed.
    installation_type: int


def action_hash(action: str) -> int:
    """The `action_hash` the file stores for an action name."""
    return ascii_key_hash(action)


def parse_manufacture_records(data: bytes) -> list[Recipe]:
    """Every recipe in file order, read with the first layout (in client
    order) whose rows end where the string table starts.

    Raises ValueError on a bad magic, or, naming where each layout broke, when
    no layout fits: an action index past the string table, an action hash or
    first item key that does not match, or rows that do not end where the
    string table starts.
    """
    end = checked_string_table_start(data, _FILE_NAME)
    actions = read_string_table(data)
    hashes = [action_hash(action) for action in actions]
    return parse_with_layouts(LAYOUTS, _FILE_NAME, lambda layout: _read_rows(data, end, actions, hashes, layout))


def _read_rows(data: bytes, end: int, actions: list[str], hashes: list[int], layout: RowLayout) -> list[Recipe]:
    pos = HEADER_SIZE
    recipes: list[Recipe] = []
    for index in range(u32(data, 4)):
        recipe, pos = _read_row(data, pos, end, index, actions, hashes, layout.head)
        recipes.append(recipe)
    check_rows_end(data, pos, f"{_FILE_NAME} rows")
    return recipes


def _read_row(
    data: bytes,
    pos: int,
    end: int,
    index: int,
    actions: list[str],
    hashes: list[int],
    head: struct.Struct,
) -> tuple[Recipe, int]:
    if pos + head.size > end:
        raise ValueError(f"{_FILE_NAME} row {index} at 0x{pos:X} runs into the string table")
    (
        first_item_key,
        check_time,
        action_index,
        success_percent,
        stored_hash,
        installation_type,
        result_group,
        material_count,
    ) = head.unpack_from(data, pos)
    if action_index >= len(actions):
        raise ValueError(f"{_FILE_NAME} row {index} points at action {action_index}, past the string table")
    if stored_hash != hashes[action_index]:
        raise ValueError(f"{_FILE_NAME} row {index} stores hash 0x{stored_hash:08X} for {actions[action_index]}")

    first = pos + head.size
    row_end = first + material_count * _MATERIAL.size
    if row_end > end:
        raise ValueError(f"{_FILE_NAME} row {index} holds {material_count:,} materials, more than fit")
    materials = tuple(Material(*_MATERIAL.unpack_from(data, offset)) for offset in range(first, row_end, _MATERIAL.size))
    if not materials or materials[0].item_key != first_item_key:
        raise ValueError(f"{_FILE_NAME} row {index} key {first_item_key} is not its first material")
    recipe = Recipe(
        action=actions[action_index],
        result_group=result_group,
        materials=materials,
        success_percent=success_percent,
        check_time=check_time,
        installation_type=installation_type,
    )
    return recipe, row_end
