"""`cultivationweather.dbss`: how weather changes the growth speed of each crop.

    u32 count | count x record:
    u32 key_prefix | u32 exchange_key | u32 weather_count | weather_count x
        (u8 weather_kind | u32 range_count | range_count x
            (f32 weather_start_rate | f32 weather_end_rate | i32 product_speed_rate))

`exchange_key` is the crop's `itemexchangesource.bss` key and
`product_speed_rate` is on the 1,000,000 = 100% scale.
`cultivationweatheroffset.dbss` (u32 count, then u32 key, u32 offset and u32
size per row) points past the key prefix. That is Layout 2 (client 2726 on).
Layout 1 (clients 1346 to 2717) stores `key_prefix`, `exchange_key` and the
offset row key as u16, so an offset row is 10 bytes. Nothing in either file
names its layout, so each is read with the first layout, in client order,
that reads it to the last byte. Layouts in
docs/file-formats/dbss/cultivationweather_dbss.md.
"""

from __future__ import annotations

import struct
from collections.abc import Callable
from dataclasses import dataclass

from _common.binary import u32
from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import COUNT_SIZE
from _common.pabr_offset import PabrOffsetRow, parse_bare_offset_rows, parse_bare_u32_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "cultivationweather.dbss"
OFFSET_FILE = "cultivationweatheroffset.dbss"
KEY_FIELD = "exchange_key"

_WEATHER_COUNT = struct.Struct("<I")
_WEATHER = struct.Struct("<BI")
_RANGE = struct.Struct("<ffi")


@dataclass(frozen=True)
class KeyLayout:
    """One documented key width. `number` is its Layout N in the doc."""

    number: int
    # key_prefix | exchange_key
    keys: struct.Struct
    offset_rows: Callable[[bytes], list[PabrOffsetRow]]
    offset_row_size: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...] = ()


# Newest first. Client 2726 widened both keys and the index key from u16 to u32.
LAYOUTS = (
    KeyLayout(2, struct.Struct("<II"), parse_bare_u32_offset_rows, 12, (ClientRange(2726),)),
    KeyLayout(1, struct.Struct("<HH"), parse_bare_offset_rows, 10, (ClientRange(1346, 2717),)),
)


def _read_weather(reader: RecordReader) -> dict:
    weather_kind, range_count = reader.unpack(_WEATHER)
    ranges = []
    for _ in range(range_count):
        start, end, speed = reader.unpack(_RANGE)
        ranges.append({"weather_start_rate": start, "weather_end_rate": end, "product_speed_rate": speed})
    return {"weather_kind": weather_kind, "ranges": ranges}


def _read_record(reader: RecordReader, layout: KeyLayout) -> dict:
    key_prefix, exchange_key = reader.unpack(layout.keys)
    (weather_count,) = reader.unpack(_WEATHER_COUNT)
    if key_prefix != exchange_key:
        raise ValueError(f"{FILE_NAME} record {exchange_key} follows the key prefix {key_prefix}")
    return {KEY_FIELD: exchange_key, "weathers": [_read_weather(reader) for _ in range(weather_count)]}


def _read_records(data: bytes, layout: KeyLayout) -> list[dict]:
    reader = RecordReader(data, COUNT_SIZE, len(data), FILE_NAME)
    records = [_read_record(reader, layout) for _ in range(u32(data, 0))]
    if not reader.at_end():
        raise ValueError(f"{FILE_NAME} has {reader.remaining():,} bytes after its last record")
    return records


def _read_offset_rows(data: bytes, layout: KeyLayout) -> list[PabrOffsetRow]:
    rows = layout.offset_rows(data)
    rows_end = COUNT_SIZE + len(rows) * layout.offset_row_size
    if rows_end != len(data):
        raise ValueError(f"rows end at 0x{rows_end:X}, the file at 0x{len(data):X}")
    return rows


def parse_cultivationweather_records(data: bytes) -> list[dict]:
    """Every record in file order, read with the first layout (in client order)
    that reads the file to its last byte.

    Raises ValueError, naming where each layout broke, when none fits: a
    record runs past the file, its key prefix differs from its key, or bytes
    follow the last record.
    """
    if len(data) < COUNT_SIZE:
        raise ValueError(f"{FILE_NAME} is too short to hold its record count")
    return parse_with_layouts(LAYOUTS, FILE_NAME, lambda layout: _read_records(data, layout))


def parse_cultivationweatheroffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row, read with the first layout (in client order) whose rows end at the last byte.

    Raises ValueError when no layout's rows fill the file.
    """
    return parse_with_layouts(LAYOUTS, OFFSET_FILE, lambda layout: _read_offset_rows(data, layout))
