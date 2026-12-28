"""`itemsubgroup.dbss`: lists of items that other tables hand out as a group.

    u32 record_count | record_count x variable-length subgroup record

    subgroup record: u32 subgroup_key | str8 item_list_text (empty) | i32 total_percent (0)
                     | u32 entry_count | entry_count x item entry
    item entry: u32 item_key | u32 select_rate | str16 condition (empty) | 119 bytes

`itemsubgroupoffset.dbss` addresses the records. Layout 3 (client 3537 on)
has 12-byte index rows and a u32 key, Layout 2 (clients 1529 to 3483) 10-byte
index rows and a u16 key. Layout 1 (clients 1246 to 1524) also lacks
`do_sechi_add_drop`, one byte of each entry. The layout is the first, in client
order, whose index rows end where the trailer says and whose records fill
their size. Each entry is read for its item key, intimacy variation, rent time
and price option. The trade stock fields are in the doc only. Full layout
in docs/file-formats/dbss/itemsubgroup_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable, Collection
from dataclasses import dataclass
from typing import NamedTuple

from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_pabr_offset_rows, parse_pabr_u32_offset_rows
from _common.pabr_strings import HEADER_SIZE, check_rows_end
from _common.record_reader import RecordReader


_FILE_NAME = "itemsubgroup.dbss"
_OFFSET_FILE = "itemsubgroupoffset.dbss"
# item_key, select_rate, then the UTF-16 unit count of the condition.
_ENTRY_HEAD = struct.Struct("<IIQ")
# After the condition: i32 intimacy_variation, i32 rent_time and u32
# price_option, with the drop flags, counts and exploration point before and
# the trade fields after them. Layout 1 has one drop flag, later layouts two.
_ENTRY_TAIL = struct.Struct("<18xi9xiI80x")
_ENTRY_TAIL_LAYOUT_1 = struct.Struct("<17xi9xiI80x")
_UTF16_SIZE = 2
# u32 data_offset and u32 size after the key of an index row.
_INDEX_ROW_TAIL = 8
# After item_list_text in a record: total_percent, then entry_count.
_AFTER_TEXT = struct.Struct("<4xI")
_U32_KEY = struct.Struct("<I")
_U16_KEY = struct.Struct("<H")


@dataclass(frozen=True)
class SubgroupLayout:
    """One documented Subgroup Record and Offset Row shape. `number` is its Layout N in the doc."""

    number: int
    # subgroup_key, in the index row and at the start of the record.
    key: struct.Struct
    # The entry after its condition.
    entry_tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    def parse_rows(self, offset_data: bytes) -> list[PabrOffsetRow]:
        parse: Callable[[bytes], list[PabrOffsetRow]] = (
            parse_pabr_u32_offset_rows if self.key.size == _U32_KEY.size else parse_pabr_offset_rows
        )
        return parse(offset_data)


# Newest first. Client 1529 added do_sechi_add_drop to the entry, client 3537
# widened the key from u16 to u32.
LAYOUTS = (
    SubgroupLayout(3, _U32_KEY, _ENTRY_TAIL, clients=(ClientRange(3537),)),
    SubgroupLayout(2, _U16_KEY, _ENTRY_TAIL, clients=(ClientRange(1529, 3483),)),
    SubgroupLayout(1, _U16_KEY, _ENTRY_TAIL_LAYOUT_1, clients=(ClientRange(1246, 1524),)),
)


class SubgroupEntry(NamedTuple):
    """One item of a subgroup."""

    # Packed `enchant_level << 24 | item_id` key, see `_common/item_key.py`.
    item_key: int
    # Amity change of the purchase: below 0 it costs Amity.
    intimacy_variation: int
    rent_time: int
    # The item's price in this list, in millionths of its `itemenchant.dbss`
    # price; 0 on trade goods.
    price_option: int


@dataclass(frozen=True)
class ItemSubgroup:
    subgroup_key: int
    entries: tuple[SubgroupEntry, ...]

    @property
    def item_keys(self) -> tuple[int, ...]:
        return tuple(entry.item_key for entry in self.entries)


def _offset_rows(offset_data: bytes, layout: SubgroupLayout) -> list[PabrOffsetRow]:
    """The index rows in the layout's key width. Raises ValueError unless they end where the trailer says."""
    rows = layout.parse_rows(offset_data)
    rows_end = HEADER_SIZE + len(rows) * (layout.key.size + _INDEX_ROW_TAIL)
    check_rows_end(offset_data, rows_end, f"{_OFFSET_FILE} rows")
    return rows


def parse_itemsubgroup_offset_rows(offset_data: bytes) -> list[PabrOffsetRow]:
    """Every `itemsubgroupoffset.dbss` row, in file order: u32 keys from client 3537, u16 before.

    Raises ValueError when in no layout the rows end where the trailer says.
    """
    return parse_with_layouts(LAYOUTS, _OFFSET_FILE, lambda layout: _offset_rows(offset_data, layout))


def parse_itemsubgroup_records(data: bytes, offset_data: bytes) -> list[ItemSubgroup]:
    """Every subgroup in offset table order.

    Raises ValueError when no layout fits the index and every record.
    """
    return _read_subgroups(data, offset_data, None)


def subgroups_by_key(data: bytes, offset_data: bytes, keys: set[int]) -> dict[int, ItemSubgroup]:
    """The subgroups among `keys` that the offset table holds, read on their own.

    Keys the table lacks are left out.
    """
    return {subgroup.subgroup_key: subgroup for subgroup in _read_subgroups(data, offset_data, keys)}


def _read_subgroups(data: bytes, offset_data: bytes, keys: Collection[int] | None) -> list[ItemSubgroup]:
    """The subgroups among `keys` (every one for None), under the first layout that fits the index and those records."""

    def read(layout: SubgroupLayout) -> list[ItemSubgroup]:
        return [
            _read_subgroup(data, row, layout)
            for row in _offset_rows(offset_data, layout)
            if keys is None or row.entry_id in keys
        ]

    return parse_with_layouts(LAYOUTS, _FILE_NAME, read)


def _read_subgroup(data: bytes, row: PabrOffsetRow, layout: SubgroupLayout) -> ItemSubgroup:
    """The subgroup record an offset row points at.

    Raises ValueError when the record runs past its size, repeats a different
    key, or its entries do not fill the size the row gives.
    """
    label = f"{_FILE_NAME} record {row.entry_id}"
    reader = RecordReader(data, row.offset, row.offset + row.size, label)
    (subgroup_key,) = reader.unpack(layout.key)
    if subgroup_key != row.entry_id:
        raise ValueError(f"{label} at 0x{row.offset:X} has key {subgroup_key}")
    reader.skip_text(wide=False)
    (entry_count,) = reader.unpack(_AFTER_TEXT)
    entries = _read_entries(data, reader.pos, row.offset + row.size, entry_count, layout.entry_tail, label)
    return ItemSubgroup(subgroup_key, entries)


def _read_entries(
    data: bytes, pos: int, end: int, count: int, tail: struct.Struct, label: str
) -> tuple[SubgroupEntry, ...]:
    """`count` entries that fill `data[pos:end]`. Raises ValueError when they do not."""
    fixed_size = _ENTRY_HEAD.size + tail.size
    entries: list[SubgroupEntry] = []
    for _ in range(count):
        if pos + fixed_size > end:
            break
        item_key, _select_rate, condition_length = _ENTRY_HEAD.unpack_from(data, pos)
        next_pos = pos + fixed_size + condition_length * _UTF16_SIZE
        if next_pos > end:
            break
        entries.append(SubgroupEntry(item_key, *tail.unpack_from(data, next_pos - tail.size)))
        pos = next_pos
    if len(entries) != count or pos != end:
        raise ValueError(f"{label} holds {count:,} entries that do not fill its size")
    return tuple(entries)
