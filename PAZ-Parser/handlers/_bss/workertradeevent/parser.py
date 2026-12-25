"""`workertradeevent.bss`: what can happen to a worker trade company on the road.

    row: u32 event_key | u32 event_type | u32 event_rate | i64 event_value_1..event_value_4
         | text description | u32 event_key_dup

`event_rate` is on the 1,000,000 = 100% scale. What the values mean depends on
`event_type`. The framing of both layouts and how each stores a text is in
`_bss/workertrade/rows.py`. Full layout in docs/file-formats/bss/workertradeevent_bss.md.
"""

from __future__ import annotations

import struct

from _bss.workertrade.rows import WorkerTradeReader, read_worker_trade_rows


FILE_NAME = "workertradeevent.bss"
KEY_FIELD = "event_key"

_HEAD = struct.Struct("<III4q")
_HEAD_FIELDS = (
    KEY_FIELD,
    "event_type",
    "event_rate",
    "event_value_1",
    "event_value_2",
    "event_value_3",
    "event_value_4",
)
_U32 = struct.Struct("<I")


def _read_row(reader: WorkerTradeReader) -> dict:
    head = dict(zip(_HEAD_FIELDS, reader.unpack(_HEAD), strict=True))
    description_kr = reader.label_text().strip()
    (event_key_dup,) = reader.unpack(_U32)
    return {**head, "description_kr": description_kr, "event_key_dup": event_key_dup}


def parse_workertradeevent_records(data: bytes) -> list[dict]:
    """Every row in file order, with its Korean description.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return read_worker_trade_rows(data, FILE_NAME, _read_row)


def event_descriptions(data: bytes | None) -> dict[int, str]:
    """The Korean description of each event key, or nothing without the file."""
    if data is None:
        return {}
    return {record[KEY_FIELD]: record["description_kr"] for record in parse_workertradeevent_records(data)}
