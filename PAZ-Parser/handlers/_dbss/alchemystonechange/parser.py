"""`alchemystonechange.dbss`: the Growth recipe of each item that grows a tier.

A u32 row count, then the rows back to back with no `PABR` magic and no
string table. A row is a head (item, main group, material and count, break
and down rates, down group) and a u64-prefixed UTF-16LE condition script.
Layout 4 (client 3045 on) adds a 12-byte tail with the result item, Layout 3
(clients 2726 to 3037) has none, Layout 2 (clients 1346 to 2717) stores the two
groups as u16, and Layout 1 (clients 1256 to 1341) also stores the item once
instead of twice. Nothing in the file names its layout, so it is read with the
first layout, in client order, whose rows end at the last byte.
`alchemystonechangeoffset.dbss` points at each row's `item_id`. Layouts in docs/file-formats/dbss/alchemystonechange_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.record_reader import RecordReader


FILE_NAME = "alchemystonechange.dbss"
OFFSET_FILE = "alchemystonechangeoffset.dbss"

_COUNT_SIZE = 4
_KEY = struct.Struct("<I")
_TAIL = struct.Struct("<III")
_HEAD_FIELDS = (
    "item_id", "main_group", "material_item_id", "material_count", "break_rate", "down_rate", "down_group",
)
_TAIL_FIELDS = ("result_item_id", "unknown_tail_04", "unknown_tail_08")
_WIDE_GROUPS = struct.Struct("<IIIqIII")
_NARROW_GROUPS = struct.Struct("<IHIqIIH")


@dataclass(frozen=True)
class ChangeLayout:
    """One documented Row shape. `number` is its Layout N in the doc."""

    number: int
    has_key: bool
    head: struct.Struct
    has_tail: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first.
LAYOUTS = (
    ChangeLayout(4, True, _WIDE_GROUPS, True, (ClientRange(3045),)),
    ChangeLayout(3, True, _WIDE_GROUPS, False, (ClientRange(2726, 3037),)),
    ChangeLayout(2, True, _NARROW_GROUPS, False, (ClientRange(1346, 2717),)),
    ChangeLayout(1, False, _NARROW_GROUPS, False, (ClientRange(1256, 1341),)),
)


def _read_row(reader: RecordReader, layout: ChangeLayout) -> dict:
    """One row. A field its layout does not store is None."""
    key = reader.unpack(_KEY)[0] if layout.has_key else None
    head = dict(zip(_HEAD_FIELDS, reader.unpack(layout.head), strict=True))
    condition = reader.text(wide=True)
    tail = reader.unpack(_TAIL) if layout.has_tail else (None,) * len(_TAIL_FIELDS)
    return {"key": key, **head, "condition": condition, **dict(zip(_TAIL_FIELDS, tail, strict=True))}


def parse_alchemystonechange_records(data: bytes) -> list[dict]:
    """Every Growth row, in file order, read with the first layout (in client
    order) whose rows end at the last byte of the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    if len(data) < _COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its row count")

    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_rows(data, layout))


def _read_rows(data: bytes, layout: ChangeLayout) -> list[dict]:
    count = u32(data, 0)
    cursor = _COUNT_SIZE
    records: list[dict] = []
    for index in range(count):
        reader = RecordReader(data, cursor, len(data), f"{FILE_NAME} row {index}")
        records.append(_read_row(reader, layout))
        cursor = reader.pos

    if cursor != len(data):
        raise ValueError(f"{FILE_NAME}: {len(data) - cursor} bytes left after row {count - 1}")
    return records
