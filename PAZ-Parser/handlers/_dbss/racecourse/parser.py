"""`racecourse.dbss`: the horse race courses, and its offset companion.

    u32 row_count | row_count x Row
    Row: u32 course_key | u32 course_key_dup | f32[3] start_position
         | f32[3] destination_position | u64 node_count | u32[node_count] nodes

On clients 1256 to 1341 (Layout 1) a row stores its key once. The offset
companion holds a u32 key, u32 offset and u32 size per row. Its `offset` is where
the last copy of the key sits. Full layout in
docs/file-formats/dbss/racecourse_dbss.md.
"""

from __future__ import annotations

import struct
from dataclasses import dataclass

from _common.client_versions import ClientRange, parse_with_layouts
from _common.counted_rows import read_counted_records, read_counted_structs
from _common.pabr_offset import PabrOffsetRow, parse_bare_u32_offset_rows
from _common.record_reader import RecordReader


FILE_NAME = "racecourse.dbss"
OFFSET_FILE = "racecourseoffset.dbss"
KEY_FIELD = "course_key"

_U32 = struct.Struct("<I")
_U64 = struct.Struct("<Q")
_POSITION = struct.Struct("<3f")
_NODE_FIELD = "node_key"


@dataclass(frozen=True)
class CourseLayout:
    """One documented row shape. `number` is its Layout N in the doc."""

    number: int
    # Test clients this layout reads (the doc's Versions table, written by
    # check_docs). They only order the tries (`client_versions.py`).
    clients: tuple[ClientRange, ...]
    has_second_key: bool


# Newest first.
LAYOUTS: tuple[CourseLayout, ...] = (
    CourseLayout(2, (ClientRange(1346, 2460),), has_second_key=True),
    CourseLayout(1, (ClientRange(1256, 1341),), has_second_key=False),
)


def _read_row(reader: RecordReader, layout: CourseLayout) -> dict:
    (course_key,) = reader.unpack(_U32)
    course_key_dup = reader.unpack(_U32)[0] if layout.has_second_key else None
    start, destination = list(reader.unpack(_POSITION)), list(reader.unpack(_POSITION))
    nodes = read_counted_structs(reader, _U32, (_NODE_FIELD,), f"{FILE_NAME} node", _U64)
    return {
        KEY_FIELD: course_key,
        "course_key_dup": course_key_dup,
        "start_position": start,
        "destination_position": destination,
        "nodes": [node[_NODE_FIELD] for node in nodes],
    }


def parse_racecourse_records(data: bytes) -> list[dict]:
    """Every course in file order, read with the first layout (in client order) that fits.

    Raises ValueError naming where each layout broke when none fits.
    """
    return parse_with_layouts(
        LAYOUTS,
        FILE_NAME,
        lambda layout: read_counted_records(data, lambda reader: _read_row(reader, layout), FILE_NAME),
    )


def parse_racecourseoffset_rows(data: bytes) -> list[PabrOffsetRow]:
    """Every index row, in file order. Raises ValueError on a count the file cannot hold."""
    return parse_bare_u32_offset_rows(data)
