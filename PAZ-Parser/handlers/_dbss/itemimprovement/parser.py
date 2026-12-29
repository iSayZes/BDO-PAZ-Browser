"""Gear Reform: `itemimprovement.dbss` and `itemimprovementsource.dbss`.

Both are a u32 count, then records back to back to the end of the file: a u32
key, a u64 count, that many u32 values and a tail. The gear records hold the
result and input item IDs, then u8 `needs_certain_stone` and the u32 reform group.
Layout 4 (client 2507 on) adds a u64-counted u16 list of contents groups, Layout 2 (clients 1396
to 1445) a u8 and Layout 3 (clients 1346 to 2498) nothing. The stone records
hold five unknown values and a tail of category, group and the default display
flag, a u16 in Layout 4 (client 2507 on) and a u8 in Layout 3 (clients 1504 to
2503). Layout 2 (clients 1346 to 1500) has no flag. The records of Layout 1 of
both files (clients 1280 to 1341) have no key.
Each file is read with the first layout, in client order, whose records end
where the file does. Each `*offset.dbss` index points 4 bytes into a record,
past the key, so the walk from the start needs no index. A Layout 1 record gets
its key from the index, which points at its start.
Layouts in docs/file-formats/dbss/itemimprovement_dbss.md and
itemimprovementsource_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Sequence
from dataclasses import dataclass
from typing import NamedTuple

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.pabr_offset import parse_bare_u32_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "itemimprovement.dbss"
OFFSET_FILE = "itemimprovementoffset.dbss"
SOURCE_FILE = "itemimprovementsource.dbss"
SOURCE_OFFSET_FILE = "itemimprovementsourceoffset.dbss"

KEY_SIZE = 4
_COUNT = struct.Struct("<I")
_KEY = struct.Struct("<I")
_LIST_COUNT = struct.Struct("<Q")
_VALUE_SIZE = 4
_TAIL_LIST_VALUE_SIZE = 2
# A gear record of five IDs is the result, then the input four times.
_RESULT_AND_INPUTS = 5


@dataclass(frozen=True)
class TailLayout:
    """One documented record tail. `number` is its Layout N in the doc."""

    number: int
    # What follows the values, up to the list of `has_tail_list`.
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()
    has_key: bool = True
    # A u64 count and that many u16 after the tail.
    has_tail_list: bool = False


# Newest first. needs_certain_stone, group, and in Layout 2 unknown_tail_5.
GEAR_LAYOUTS = (
    TailLayout(4, struct.Struct("<BI"), (ClientRange(2507),), has_tail_list=True),
    TailLayout(3, struct.Struct("<BI"), (ClientRange(1346, 1391), ClientRange(1450, 2498))),
    TailLayout(2, struct.Struct("<BIB"), (ClientRange(1396, 1445),)),
    TailLayout(1, struct.Struct("<BI"), (ClientRange(1280, 1341),), has_key=False),
)
# Newest first. category, group, and from Layout 3 on is_default_display.
SOURCE_LAYOUTS = (
    TailLayout(4, struct.Struct("<IIH"), (ClientRange(2507),)),
    TailLayout(3, struct.Struct("<IIB"), (ClientRange(1504, 2503),)),
    TailLayout(2, struct.Struct("<II"), (ClientRange(1346, 1500),)),
    TailLayout(1, struct.Struct("<II"), (ClientRange(1280, 1341),), has_key=False),
)


class _KeyedList(NamedTuple):
    start: int
    # None when neither the record nor the index has it.
    key: int | None
    values: tuple[int, ...]
    tail: tuple
    tail_list: tuple[int, ...]


def _keyed_lists(
    data: bytes, file_name: str, layouts: Sequence[TailLayout], index: bytes | None
) -> list[_KeyedList]:
    """Every record of a keyed-list file in file order, read with the first layout that fits.

    `index` is the file's `*offset.dbss`, the keys of a layout without them.

    Raises ValueError when the file cannot hold its count, or when under no
    layout every record stays inside the file and the records end where it does.
    """
    if len(data) < _COUNT.size:
        raise ValueError(f"{file_name} is too short to hold its record count")

    return parse_with_layouts(layouts, file_name, lambda layout: _walk(data, file_name, layout, index))


def _walk(data: bytes, file_name: str, layout: TailLayout, index: bytes | None) -> list[_KeyedList]:
    """Every record under one layout. Raises ValueError where the walk breaks."""
    index_keys = {} if layout.has_key else _keys_by_start(index)
    count = u32(data, 0)
    pos = _COUNT.size
    records: list[_KeyedList] = []
    for _ in range(count):
        reader = RecordReader(data, pos, len(data), f"{file_name} record at 0x{pos:X}")
        key = reader.unpack(_KEY)[0] if layout.has_key else index_keys.get(pos)
        values = _counted_values(reader, "I", _VALUE_SIZE)
        tail = reader.unpack(layout.tail)
        tail_list = _counted_values(reader, "H", _TAIL_LIST_VALUE_SIZE) if layout.has_tail_list else ()
        records.append(_KeyedList(pos, key, values, tail, tail_list))
        pos = reader.pos
    if pos != len(data):
        raise ValueError(f"{file_name} has {len(data) - pos:,} bytes after its {count:,} records")
    return records


def _keys_by_start(index: bytes | None) -> dict[int, int]:
    """Key per record start of a layout without keys, empty without the index."""
    if index is None:
        return {}
    return {row.offset: row.entry_id for row in parse_bare_u32_offset_rows(index)}


def _counted_values(reader: RecordReader, code: str, size: int) -> tuple[int, ...]:
    """A u64 count, then that many values of the struct `code`. Raises ValueError when more than fit."""
    (count,) = reader.unpack(_LIST_COUNT)
    if count * size > reader.remaining():
        raise ValueError(f"a list at 0x{reader.pos:X} holds {count:,} values, more than fit")
    return reader.unpack(struct.Struct(f"<{count}{code}"))


def parse_itemimprovement_records(data: bytes, index: bytes | None = None) -> list[dict]:
    """Every gear reform record, in file order.

    `index` is `itemimprovementoffset.dbss`. Only Layout 1 needs it, and `key`
    is None there without it.

    A five-ID record names its result and input, a one-ID record only the
    input gear, and an empty record (clients 1280 to 1324) neither. Raises
    ValueError when no layout fits, on any other count, or on four input slots
    that differ.
    """
    return [_gear_record(record) for record in _keyed_lists(data, FILE_NAME, GEAR_LAYOUTS, index)]


def _gear_record(record: _KeyedList) -> dict:
    needs_certain_stone, group, *_later_tail = record.tail
    values = record.values
    if len(values) == _RESULT_AND_INPUTS:
        result_id, *inputs = values
        if len(set(inputs)) != 1:
            raise ValueError(f"{FILE_NAME} key {record.key} has differing inputs {inputs}")
    elif len(values) == 1:
        result_id, inputs = None, list(values)
    elif not values:
        result_id, inputs = None, [None]
    else:
        raise ValueError(f"{FILE_NAME} key {record.key} holds {len(values)} items, not 5, 1 or 0")

    return {
        "key": record.key,
        "result_id": result_id,
        "input_id": inputs[0],
        "group": group,
        "offset": record.start,
        "needs_certain_stone": needs_certain_stone,
        "contents_group_keys": list(record.tail_list),
    }


def parse_itemimprovementsource_records(data: bytes, index: bytes | None = None) -> list[dict]:
    """Every reform stone record, in file order.

    `index` is `itemimprovementsourceoffset.dbss`. Only Layout 1 needs it, and
    `item_id` is None there without it. `is_default_display` is None on a layout
    without it. Raises ValueError when no layout fits.
    """
    return [_source_record(record) for record in _keyed_lists(data, SOURCE_FILE, SOURCE_LAYOUTS, index)]


def _source_record(record: _KeyedList) -> dict:
    category, group, *display_flag = record.tail
    return {
        "item_id": record.key,
        "category": category,
        "group": group,
        "is_default_display": bool(display_flag[0]) if display_flag else None,
        "offset": record.start,
        "results": list(record.values),
    }
