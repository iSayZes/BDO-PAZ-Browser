"""Gear Reform: `itemimprovement.dbss` and `itemimprovementsource.dbss`.

Both are a u32 count, then records back to back to the end of the file: a u32
key, a u64 count, that many u32 values and a fixed tail. The gear records hold
the result and input item IDs and a tail with the reform group at `+1`: 13
bytes in Layout 2 (client 3258 on), 5 in Layout 1 (clients 1346 to 2498). The
stone records hold five unknown values and a tail of category, group and the
default display flag, a u16 in Layout 2 (client 2507 on) and a u8 in Layout 1
(clients 1504 to 2503). Each file is read with the first layout, in client
order, whose records end where the file does. Each `*offset.dbss` index
points 4 bytes into a record, past the key, so the walk from the start needs
no index. Layouts in docs/file-formats/dbss/itemimprovement_dbss.md and
itemimprovementsource_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Sequence
from dataclasses import dataclass
from typing import NamedTuple

from _common.binary import u32
from _common.client_versions import ClientRange, client_order
from _common.record_reader import RecordReader


FILE_NAME = "itemimprovement.dbss"
OFFSET_FILE = "itemimprovementoffset.dbss"
SOURCE_FILE = "itemimprovementsource.dbss"
SOURCE_OFFSET_FILE = "itemimprovementsourceoffset.dbss"

KEY_SIZE = 4
_COUNT = struct.Struct("<I")
_LIST_HEAD = struct.Struct("<IQ")  # key, value count
_VALUE_SIZE = 4
# A gear record of five IDs is the result, then the input four times.
_RESULT_AND_INPUTS = 5


@dataclass(frozen=True)
class TailLayout:
    """One documented record tail. `number` is its Layout N in the doc."""

    number: int
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. unknown_tail_0, group, unknown_tail_2.
GEAR_LAYOUTS = (
    TailLayout(2, struct.Struct("<BB11s"), (ClientRange(3258),)),
    TailLayout(1, struct.Struct("<BB3s"), (ClientRange(1346, 2498),)),
)
# Newest first. category, group, is_default_display.
SOURCE_LAYOUTS = (
    TailLayout(2, struct.Struct("<IIH"), (ClientRange(2507),)),
    TailLayout(1, struct.Struct("<IIB"), (ClientRange(1504, 2503),)),
)


class _KeyedList(NamedTuple):
    start: int
    key: int
    values: tuple[int, ...]
    tail: tuple


def _keyed_lists(data: bytes, file_name: str, layouts: Sequence[TailLayout]) -> list[_KeyedList]:
    """Every record of a keyed-list file in file order, read with the first layout that fits.

    Raises ValueError when the file cannot hold its count, or when under no
    layout every record stays inside the file and the records end where it does.
    """
    if len(data) < _COUNT.size:
        raise ValueError(f"{file_name} is too short to hold its record count")

    breaks: list[str] = []
    for layout in client_order(layouts, lambda layout: layout.clients):
        try:
            return _walk(data, file_name, layout.tail)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{file_name} fits no known layout ({'; '.join(breaks)})")


def _walk(data: bytes, file_name: str, tail: struct.Struct) -> list[_KeyedList]:
    """Every record under one tail. Raises ValueError where the walk breaks."""
    count = u32(data, 0)
    pos = _COUNT.size
    records: list[_KeyedList] = []
    for _ in range(count):
        reader = RecordReader(data, pos, len(data), f"{file_name} record at 0x{pos:X}")
        key, value_count = reader.unpack(_LIST_HEAD)
        if value_count * _VALUE_SIZE > reader.remaining():
            raise ValueError(f"{file_name} record at 0x{pos:X} holds {value_count:,} values, more than fit")
        values = reader.unpack(struct.Struct(f"<{value_count}I"))
        records.append(_KeyedList(pos, key, values, reader.unpack(tail)))
        pos = reader.pos
    if pos != len(data):
        raise ValueError(f"{file_name} has {len(data) - pos:,} bytes after its {count:,} records")
    return records


def parse_itemimprovement_records(data: bytes) -> list[dict]:
    """Every gear reform record, in file order.

    A five-ID record names its result and input; a one-ID record names only
    the input gear. Raises ValueError when no layout fits, on any other
    count, or on four input slots that differ.
    """
    return [_gear_record(record) for record in _keyed_lists(data, FILE_NAME, GEAR_LAYOUTS)]


def _gear_record(record: _KeyedList) -> dict:
    unknown_tail_0, group, unknown_tail_2 = record.tail
    values = record.values
    if len(values) == _RESULT_AND_INPUTS:
        result_id, *inputs = values
        if len(set(inputs)) != 1:
            raise ValueError(f"{FILE_NAME} key {record.key} has differing inputs {inputs}")
    elif len(values) == 1:
        result_id, inputs = None, list(values)
    else:
        raise ValueError(f"{FILE_NAME} key {record.key} holds {len(values)} items, not 5 or 1")

    return {
        "key": record.key,
        "result_id": result_id,
        "input_id": inputs[0],
        "group": group,
        "offset": record.start,
        "unknown_tail_0": unknown_tail_0,
        "unknown_tail_2": unknown_tail_2.hex(),
    }


def parse_itemimprovementsource_records(data: bytes) -> list[dict]:
    """Every reform stone record, in file order. Raises ValueError when no layout fits."""
    return [_source_record(record) for record in _keyed_lists(data, SOURCE_FILE, SOURCE_LAYOUTS)]


def _source_record(record: _KeyedList) -> dict:
    category, group, is_default_display = record.tail
    return {
        "item_id": record.key,
        "category": category,
        "group": group,
        "is_default_display": bool(is_default_display),
        "offset": record.start,
        "results": list(record.values),
    }
