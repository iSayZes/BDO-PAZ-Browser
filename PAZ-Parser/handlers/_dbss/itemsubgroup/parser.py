"""`itemsubgroup.dbss`: lists of items that other tables hand out as a group.

    u32 record_count | record_count x variable-length subgroup record

    subgroup record: u32 subgroup_key | 12 zero bytes | u32 entry_count
                     | entry_count x 135-byte item entry (u32 item_key first)

`itemsubgroupoffset.dbss` addresses the records. Layout 2 (client 3537 on)
has 12-byte index rows with a u32 key and 12 zero bytes in the record head;
Layout 1 (clients 1529 to 3483) 10-byte index rows with a u16 key and 10 zero
bytes. The index rows end where its trailer says in one layout only, which
picks the layout. Each entry is read for its item key, intimacy variation, rent
time and price option; the trade stock fields are in the doc only. Full layout
in docs/file-formats/dbss/itemsubgroup_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass
from typing import NamedTuple

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import PabrOffsetRow, parse_pabr_offset_rows, parse_pabr_u32_offset_rows
from _common.pabr_strings import HEADER_SIZE, check_rows_end


_OFFSET_FILE = "itemsubgroupoffset.dbss"
# u32 item_key, i32 intimacy_variation at +0x22, u8 rent_time at +0x2F and
# u32 price_option at +0x33 of a 135-byte entry.
_ENTRY = struct.Struct("<I30xi9xB3xI80x")
# u32 data_offset and u32 size after the key of an index row.
_INDEX_ROW_TAIL = 8
_ENTRY_COUNT_SIZE = 4


@dataclass(frozen=True)
class SubgroupLayout:
    """One documented Subgroup Record and Offset Row shape. `number` is its Layout N in the doc."""

    number: int
    # Bytes of the key in an index row: u32 or u16.
    key_size: int
    # Where entry_count sits in a record, after the key and the zero bytes.
    entry_count_at: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()

    @property
    def entries_at(self) -> int:
        return self.entry_count_at + _ENTRY_COUNT_SIZE

    def parse_rows(self, offset_data: bytes) -> list[PabrOffsetRow]:
        parse: Callable[[bytes], list[PabrOffsetRow]] = (
            parse_pabr_u32_offset_rows if self.key_size == 4 else parse_pabr_offset_rows
        )
        return parse(offset_data)


# Newest first. Client 3537 widened the index key from u16 to u32 and the
# record's zero block from 10 to 12 bytes.
LAYOUTS = (
    SubgroupLayout(2, key_size=4, entry_count_at=0x10, clients=(ClientRange(3537),)),
    SubgroupLayout(1, key_size=2, entry_count_at=0x0E, clients=(ClientRange(1529, 3483),)),
)


class SubgroupEntry(NamedTuple):
    """One item of a subgroup, in the order `_ENTRY` unpacks it."""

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


def _layout_rows(offset_data: bytes) -> tuple[SubgroupLayout, list[PabrOffsetRow]]:
    """The first layout, in client order, whose index rows end where the trailer says, and its rows.

    Raises ValueError when no layout's rows end there.
    """
    return parse_with_layouts(LAYOUTS, _OFFSET_FILE, lambda layout: (layout, _offset_rows(offset_data, layout)))


def _offset_rows(offset_data: bytes, layout: SubgroupLayout) -> list[PabrOffsetRow]:
    """The index rows in the layout's key width. Raises ValueError unless they end where the trailer says."""
    rows = layout.parse_rows(offset_data)
    rows_end = HEADER_SIZE + len(rows) * (layout.key_size + _INDEX_ROW_TAIL)
    check_rows_end(offset_data, rows_end, f"{_OFFSET_FILE} rows")
    return rows


def parse_itemsubgroup_offset_rows(offset_data: bytes) -> list[PabrOffsetRow]:
    """Every `itemsubgroupoffset.dbss` row, in file order: u32 keys from client 3537, u16 before.

    Raises ValueError like `_layout_rows()`.
    """
    return _layout_rows(offset_data)[1]


def parse_itemsubgroup_records(data: bytes, offset_data: bytes) -> list[ItemSubgroup]:
    """Every subgroup in offset table order.

    Raises ValueError when the index fits no layout or a record does not match its offset row.
    """
    layout, rows = _layout_rows(offset_data)
    return [_read_subgroup(data, row, layout) for row in rows]


def subgroups_by_key(data: bytes, offset_data: bytes, keys: set[int]) -> dict[int, ItemSubgroup]:
    """The subgroups among `keys` that the offset table holds, read on their own.

    Keys the table lacks are left out.
    """
    layout, rows = _layout_rows(offset_data)
    return {row.entry_id: _read_subgroup(data, row, layout) for row in rows if row.entry_id in keys}


def _read_subgroup(data: bytes, row: PabrOffsetRow, layout: SubgroupLayout) -> ItemSubgroup:
    """The subgroup record an offset row points at.

    Raises ValueError when the record runs past the file, repeats a different
    key, or its entry count does not fill the size the row gives.
    """
    start, end = row.offset, row.offset + row.size
    if row.size < layout.entries_at or end > len(data):
        raise ValueError(f"itemsubgroup record {row.entry_id} at 0x{start:X} is outside the file")

    subgroup_key = u32(data, start)
    if subgroup_key != row.entry_id:
        raise ValueError(
            f"itemsubgroup record at 0x{start:X} has key {subgroup_key}, "
            f"its offset row says {row.entry_id}"
        )

    entry_count = u32(data, start + layout.entry_count_at)
    if layout.entries_at + entry_count * _ENTRY.size != row.size:
        raise ValueError(
            f"itemsubgroup record {subgroup_key} holds {entry_count:,} entries "
            f"but is {row.size:,} bytes"
        )

    first = start + layout.entries_at
    entries = tuple(SubgroupEntry._make(fields) for fields in _ENTRY.iter_unpack(data[first:end]))
    return ItemSubgroup(subgroup_key, entries)
