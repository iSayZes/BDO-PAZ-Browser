"""`eventmanagement.bss`: the scheduled world events and the event contents they set.

    PABR | u32 event_count | event_count x 15-byte Event Row
    | u32 contents_count | contents_count x 22-byte Contents Row
    | string table | u32 string_table_start | u32 0

Every text of both tables is a string table index (`*_ref`); the records
carry the index and its text. That is Layout 4 (client 805 on). The older files
have no PABR frame and hold each text as a str16 in the row:

    u32 event_count | event_count x Event Row
    | u32 contents_count | contents_count x Contents Row

Layout 3 (clients 652 to 794) has the fields of Layout 4, Layout 2 (526 to 643)
two parameters per contents row instead of four, and Layout 1 (435 to 521) also
stores the key of both rows twice. Layouts in
docs/file-formats/bss/eventmanagement_bss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass
from typing import NamedTuple

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import COUNT_SIZE, read_counted_structs
from _common.pabr_frame import LAST_BARE_CLIENT, PABR_CLIENT
from _common.pabr_strings import HEADER_SIZE, checked_string_table_start, read_string_table, string_at
from _common.record_reader import RecordReader


FILE_NAME = "eventmanagement.bss"

# Separates the `event_contents_no` values of `setted_event`.
SETTED_EVENT_SEPARATOR = ","

_EVENT_FIELDS = ("event_no", "event_name_ref", "condition_ref", "setted_event_ref", "is_running")
_EVENT_ROW = struct.Struct("<HIIIB")
_CONTENTS_FIELDS = (
    "event_contents_no",
    "function_ref",
    "param_1_ref",
    "param_2_ref",
    "param_3_ref",
    "param_4_ref",
)
_CONTENTS_ROW = struct.Struct("<HIIIII")

# Each string index field and the record field that holds its text.
_EVENT_TEXTS = (
    ("event_name_ref", "event_name"),
    ("condition_ref", "condition"),
    ("setted_event_ref", "setted_event"),
)
_CONTENTS_TEXTS = (
    ("function_ref", "function"),
    ("param_1_ref", "param_1"),
    ("param_2_ref", "param_2"),
    ("param_3_ref", "param_3"),
    ("param_4_ref", "param_4"),
)


_U32 = struct.Struct("<I")
_KEY = struct.Struct("<H")
_IS_RUNNING = struct.Struct("<B")


@dataclass(frozen=True)
class EventLayout:
    """One documented file shape. `number` is its Layout N in the doc."""

    number: int
    # The PABR frame with a string table. Without it the rows hold their texts.
    is_pabr: bool
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    param_count: int = 4
    has_key_dup: bool = False


# Newest first.
LAYOUTS = (
    EventLayout(4, True, (ClientRange(PABR_CLIENT),)),
    EventLayout(3, False, (ClientRange(652, LAST_BARE_CLIENT),)),
    EventLayout(2, False, (ClientRange(526, 643),), param_count=2),
    EventLayout(1, False, (ClientRange(435, 521),), param_count=2, has_key_dup=True),
)


class EventManagementTables(NamedTuple):
    events: list[dict]
    contents: list[dict]


def parse_eventmanagement(data: bytes) -> EventManagementTables:
    """Both tables in file order, each string index joined with its text.

    The indexes are None in Layouts 1 to 3, `param_3` and `param_4` in Layouts
    1 and 2. Raises ValueError when under no layout the rows end where the
    string table or the file does.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: _read_pabr_tables(data) if layout.is_pabr else _read_text_tables(data, layout),
    )


def _read_pabr_tables(data: bytes) -> EventManagementTables:
    rows_end = checked_string_table_start(data, FILE_NAME)
    # The event count sits right after the magic, inside the 8-byte header.
    reader = RecordReader(data, HEADER_SIZE - COUNT_SIZE, rows_end, f"{FILE_NAME} rows")
    events = read_counted_structs(reader, _EVENT_ROW, _EVENT_FIELDS, "event rows")
    contents = read_counted_structs(reader, _CONTENTS_ROW, _CONTENTS_FIELDS, "contents rows")
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} rows end at 0x{reader.pos:X} but the string table starts at 0x{rows_end:X}")

    strings = read_string_table(data)
    return EventManagementTables(
        [_with_texts(event, _EVENT_TEXTS, strings) for event in events],
        [_with_texts(row, _CONTENTS_TEXTS, strings) for row in contents],
    )


def _read_text_tables(data: bytes, layout: EventLayout) -> EventManagementTables:
    """The tables of the files whose rows hold their texts."""
    reader = RecordReader(data, 0, len(data), FILE_NAME)
    (event_count,) = reader.unpack(_U32)
    events = [_read_text_event(reader, layout) for _ in range(event_count)]
    (contents_count,) = reader.unpack(_U32)
    contents = [_read_text_contents(reader, layout) for _ in range(contents_count)]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} rows end at 0x{reader.pos:X}, the file at 0x{len(data):X}")
    return EventManagementTables(events, contents)


def _read_text_event(reader: RecordReader, layout: EventLayout) -> dict:
    event_no = _read_key(reader, layout)
    texts = _read_texts(reader, _EVENT_TEXTS, len(_EVENT_TEXTS))
    (is_running,) = reader.unpack(_IS_RUNNING)
    return {"event_no": event_no, **texts, "is_running": is_running}


def _read_text_contents(reader: RecordReader, layout: EventLayout) -> dict:
    event_contents_no = _read_key(reader, layout)
    # The function, then the parameters.
    return {"event_contents_no": event_contents_no, **_read_texts(reader, _CONTENTS_TEXTS, 1 + layout.param_count)}


def _read_key(reader: RecordReader, layout: EventLayout) -> int:
    (key,) = reader.unpack(_KEY)
    if layout.has_key_dup and reader.unpack(_KEY) != (key,):
        raise ValueError(f"{FILE_NAME} row {key}: its second key differs")
    return key


def _read_texts(reader: RecordReader, texts: tuple[tuple[str, str], ...], stored: int) -> dict:
    """The first `stored` texts of a row, None for the later ones and for every string index."""
    return {
        **{ref_field: None for ref_field, _ in texts},
        **{
            text_field: reader.text(wide=True) if position < stored else None
            for position, (_, text_field) in enumerate(texts)
        },
    }


def setted_contents_keys(setted_event: str) -> list[int]:
    """The `event_contents_no` values of a `setted_event` text, in order.

    Raises ValueError on an entry that is not a number.
    """
    entries = [entry.strip() for entry in setted_event.split(SETTED_EVENT_SEPARATOR)]
    try:
        return [int(entry) for entry in entries if entry]
    except ValueError as ex:
        raise ValueError(f"{FILE_NAME}: setted event list {setted_event!r} is not a list of numbers") from ex


def _with_texts(record: dict, texts: tuple[tuple[str, str], ...], strings: list[str]) -> dict:
    return {**record, **{text_field: string_at(strings, record[ref_field]) for ref_field, text_field in texts}}
