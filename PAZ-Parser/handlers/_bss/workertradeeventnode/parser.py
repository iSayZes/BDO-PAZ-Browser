"""`workertradeeventnode.bss`: the trade events that can happen at each node.

    row: u32 waypoint_key | event_count | event_count x u32 event_key
         | u32 unknown_event_keys_00 | u32 waypoint_key_dup

`event_count` is a u64, a u32 in Layout 1. Layout 3 is a `PABR` file, Layouts 1
and 2 are the bare rows (`_bss/workertrade/rows.py`). The event keys are those
of `workertradeevent.bss`. Full layout in
docs/file-formats/bss/workertradeeventnode_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _bss.workertrade.rows import WorkerTradeLayout, WorkerTradeReader, read_layout_rows
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_structs


FILE_NAME = "workertradeeventnode.bss"
KEY_FIELD = "waypoint_key"

_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
_TAIL = struct.Struct("<II")


@dataclass(frozen=True)
class EventNodeLayout(WorkerTradeLayout):
    """A worker trade framing with the width of the event count."""

    event_count: struct.Struct


# Newest first.
LAYOUTS = (
    EventNodeLayout(3, True, (ClientRange(805),), _U64),
    EventNodeLayout(2, False, (ClientRange(485, 794),), _U64),
    EventNodeLayout(1, False, (ClientRange(435, 478),), _U32),
)


def _read_row(reader: WorkerTradeReader, layout: EventNodeLayout) -> dict:
    (waypoint_key,) = reader.unpack(_U32)
    events = read_counted_structs(reader, _U32, ("event_key",), f"{FILE_NAME} event", layout.event_count)
    unknown_event_keys_00, waypoint_key_dup = reader.unpack(_TAIL)
    return {
        KEY_FIELD: waypoint_key,
        "event_keys": [event["event_key"] for event in events],
        "unknown_event_keys_00": unknown_event_keys_00,
        "waypoint_key_dup": waypoint_key_dup,
    }


def parse_workertradeeventnode_records(data: bytes) -> list[dict]:
    """Every row in file order, read with the first layout (in client order) that fits the file.

    Raises ValueError, naming where each layout broke, when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_layout_rows(data, FILE_NAME, lambda reader: _read_row(reader, layout), layout),
    )
