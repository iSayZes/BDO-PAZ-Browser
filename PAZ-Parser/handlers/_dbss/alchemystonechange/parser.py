"""`alchemystonechange.dbss`: the Growth recipe of each item that grows a tier.

A u32 row count, then the rows back to back with no `PABR` magic and no
string table. A Layout 2 row (client 3045 on) is a fixed head (key, item,
material and count), a u64-prefixed UTF-16LE condition script and a 12-byte
tail (result item and two unknown u32). A Layout 1 row (clients 1346 to
2717) holds the u16 main group after the item, the break and down rates and
the u16 down group before the condition, and no tail. Nothing in the file names its layout, so it is read with the first
layout, in client order, whose rows end at the last byte.
`alchemystonechangeoffset.dbss` points at each row's `item_id`, 4 bytes past
its key. Layout in docs/file-formats/dbss/alchemystonechange_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, client_order
from _common.record_reader import RecordReader


FILE_NAME = "alchemystonechange.dbss"
OFFSET_FILE = "alchemystonechangeoffset.dbss"

_COUNT_SIZE = 4
_HEAD = struct.Struct("<IIIII")
_UNKNOWN_14 = struct.Struct("<16s")
_TAIL = struct.Struct("<III")
# key, item_id, main_group, material_item_id, material_count, unknown_12,
# break_rate, down_rate, down_group
_OLD_HEAD = struct.Struct("<IIHIIIIIH")

# Fields only one layout stores. The other layout's records hold None.
_LAYOUT_2_ONLY = ("unknown_08", "unknown_14", "result_item_id", "unknown_tail_04", "unknown_tail_08")
_LAYOUT_1_ONLY = ("main_group", "unknown_12", "break_rate", "down_rate", "down_group")


def _read_row_v2(reader: RecordReader) -> dict:
    key, item_id, unknown_08, material_item_id, material_count = reader.unpack(_HEAD)
    (unknown_14,) = reader.unpack(_UNKNOWN_14)
    condition = reader.text(wide=True)
    result_item_id, unknown_tail_04, unknown_tail_08 = reader.unpack(_TAIL)
    return {
        "key": key,
        "item_id": item_id,
        "unknown_08": unknown_08,
        "material_item_id": material_item_id,
        "material_count": material_count,
        "unknown_14": unknown_14.hex(),
        "condition": condition,
        "result_item_id": result_item_id,
        "unknown_tail_04": unknown_tail_04,
        "unknown_tail_08": unknown_tail_08,
        **dict.fromkeys(_LAYOUT_1_ONLY),
    }


def _read_row_v1(reader: RecordReader) -> dict:
    (
        key,
        item_id,
        main_group,
        material_item_id,
        material_count,
        unknown_12,
        break_rate,
        down_rate,
        down_group,
    ) = reader.unpack(_OLD_HEAD)
    condition = reader.text(wide=True)
    return {
        "key": key,
        "item_id": item_id,
        "material_item_id": material_item_id,
        "material_count": material_count,
        "condition": condition,
        **dict.fromkeys(_LAYOUT_2_ONLY),
        "main_group": main_group,
        "unknown_12": unknown_12,
        "break_rate": break_rate,
        "down_rate": down_rate,
        "down_group": down_group,
    }


@dataclass(frozen=True)
class ChangeLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    read_row: Callable[[RecordReader], dict]
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    ChangeLayout(2, _read_row_v2, (ClientRange(3045),)),
    ChangeLayout(1, _read_row_v1, (ClientRange(1346, 2717),)),
)


def parse_alchemystonechange_records(data: bytes) -> list[dict]:
    """Every Growth row, in file order, read with the first layout (in client
    order) whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")

    breaks: list[str] = []
    for layout in client_order(LAYOUTS, lambda layout: layout.clients):
        try:
            return _read_rows(data, layout)
        except ValueError as error:
            breaks.append(f"Layout {layout.number}: {error}")
    raise ValueError(f"{FILE_NAME} fits no known layout ({'; '.join(breaks)})")


def _read_rows(data: bytes, layout: ChangeLayout) -> list[dict]:
    count = u32(data, 0)
    cursor = _COUNT_SIZE
    records: list[dict] = []
    for index in range(count):
        reader = RecordReader(data, cursor, len(data), f"{FILE_NAME} row {index}")
        records.append(layout.read_row(reader))
        cursor = reader.pos

    if cursor != len(data):
        raise ValueError(f"{FILE_NAME}: {len(data) - cursor} bytes left after row {count - 1}")
    return records
