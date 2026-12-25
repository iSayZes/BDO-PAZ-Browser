"""`maincategory.dbss`: the Pearl Shop main categories.

    u32 count | count x (u16 category_id | u32 display_order | u32 tab_image_no
                         | u32 category_type | str8 icon_path
                         | u32 event_category | u8 is_display)

That is Layout 2 (client 2151 on). Layout 1 (clients 1286 to 2147) records
end after `event_category`, with no `is_display`, which then reads as None.
Nothing in the file names its layout, so it is read with the first layout,
in client order, whose records end at their offset row's size.

`maincategoryoffset.dbss` (no magic, no trailer) holds a u16 category ID, the
absolute u32 offset of its record, a u16 size and a u16 that is always 0 per
row. Layouts in docs/file-formats/dbss/maincategory_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "maincategory.dbss"
OFFSET_FILE = "maincategoryoffset.dbss"

_COUNT_SIZE = 4
# u16 category_id | u32 record_offset | u16 record_size | u16 unknown_08
_OFFSET_ROW = struct.Struct("<HIHH")
# u16 category_id | u32 display_order | u32 tab_image_no | u32 category_type
_HEAD = struct.Struct("<HIII")
_TAIL_FIELDS = ("event_category", "is_display")


@dataclass(frozen=True)
class RecordLayout:
    """One documented Category Record shape. `number` is its Layout N in the doc."""

    number: int
    # The fields after icon_path, in file order: the first ones of `_TAIL_FIELDS`.
    tail: struct.Struct
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2151 added is_display.
LAYOUTS = (
    RecordLayout(2, struct.Struct("<IB"), (ClientRange(2151),)),
    RecordLayout(1, struct.Struct("<I"), (ClientRange(1286, 2147),)),
)


def parse_maincategoryoffset_records(data: bytes) -> list[dict]:
    """Every index row in file order.

    Raises ValueError when the file is shorter than its declared rows.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{OFFSET_FILE} is too short to hold its row count")
    count = u32(data, 0)
    rows_end = _COUNT_SIZE + count * _OFFSET_ROW.size
    if rows_end > len(data):
        raise ValueError(f"{OFFSET_FILE} declares {count:,} rows past the end of the file")
    return [
        {"category_id": category_id, "record_offset": offset, "record_size": size, "unknown_08": unknown_08}
        for category_id, offset, size, unknown_08 in _OFFSET_ROW.iter_unpack(data[_COUNT_SIZE:rows_end])
    ]


def parse_maincategory_records(data: bytes, offset_data: bytes) -> list[dict]:
    """Every category in offset table order, read with the first layout (in
    client order) whose records all end at their offset row's size.

    Raises ValueError, naming where each layout broke, when none fits: a
    record runs past its offset row, names another category than its row, or
    leaves bytes over.
    """
    rows = parse_maincategoryoffset_records(offset_data)
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: [_read_category(data, row, layout) for row in rows])


def _read_category(data: bytes, row: dict, layout: RecordLayout) -> dict:
    start = row["record_offset"]
    label = f"{FILE_NAME} category {row['category_id']}"
    reader = RecordReader(data, start, start + row["record_size"], label)
    category_id, display_order, tab_image_no, category_type = reader.unpack(_HEAD)
    if category_id != row["category_id"]:
        raise ValueError(f"{label}: the record at 0x{start:X} names category {category_id}")
    icon_path = reader.text(wide=False)
    tail = dict(zip(_TAIL_FIELDS, reader.unpack(layout.tail)))
    if not reader.at_end():
        raise ValueError(f"{label}: {reader.remaining()} bytes left after the record")
    return {
        "category_id": category_id,
        "display_order": display_order,
        "tab_image_no": tab_image_no,
        "category_type": category_type,
        "icon_path": icon_path,
        "event_category": tail["event_category"],
        "is_display": bool(tail["is_display"]) if "is_display" in tail else None,
    }
