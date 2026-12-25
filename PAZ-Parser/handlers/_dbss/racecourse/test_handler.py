"""Checks on small built files: clients up to 2460 ship the table, the live client has none."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry
from tests.offset_rows import offset_row_problems

from .handler import RaceCourseHandler, race_course_offset_handler
from .parser import (
    FILE_NAME,
    LAYOUTS,
    OFFSET_FILE,
    CourseLayout,
    parse_racecourse_records,
    parse_racecourseoffset_rows,
)


_COURSES = ((3, [301, 302, 303]), (7, []))
_KEY = struct.Struct("<I")


def _entry(name: str) -> PazEntry:
    return PazEntry("", f"gamecommondata/binary/{name}", 0, 0, 0, 0, 0)


def _files(layout: CourseLayout) -> tuple[bytes, bytes]:
    """The table and its offset companion, whose offsets point at the last copy of the key."""
    data = index = _KEY.pack(len(_COURSES))
    for key, nodes in _COURSES:
        data += _KEY.pack(key) if layout.has_second_key else b""
        row = _KEY.pack(key) + struct.pack("<6f", 1, 2, 3, 4, 5, 6)
        row += struct.pack(f"<Q{len(nodes)}I", len(nodes), *nodes)
        index += struct.pack("<III", key, len(data), len(row))
        data += row
    return data, index


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout-{layout.number}")
def test_every_layout_reads_its_own_rows(layout: CourseLayout) -> None:
    data, index = _files(layout)
    records = parse_racecourse_records(data)
    assert [(record["course_key"], record["nodes"]) for record in records] == list(_COURSES)
    assert records[0]["course_key_dup"] == (3 if layout.has_second_key else None)
    assert records[1]["start_position"] == [1.0, 2.0, 3.0]
    assert records[1]["destination_position"] == [4.0, 5.0, 6.0]

    lead = _KEY.size if layout.has_second_key else 0
    assert not offset_row_problems(data, parse_racecourseoffset_rows(index), _KEY, lead=lead)
    offsets = race_course_offset_handler().get_records(index, _entry(OFFSET_FILE), {})
    assert [record["course_key"] for record in offsets] == [key for key, _ in _COURSES]


def test_the_table_shows_positions_and_nodes() -> None:
    handler = RaceCourseHandler()
    handler.lang = "en"
    records = handler.get_records(_files(LAYOUTS[0])[0], _entry(FILE_NAME), {})
    html = handler.render_records_page(records, 0, len(records))
    assert "1, 2, 3" in html
    assert "302" in html


def test_a_truncated_file_raises() -> None:
    data, index = _files(LAYOUTS[0])
    (record,) = RaceCourseHandler().get_records(data[:-1], _entry(FILE_NAME), {})
    assert FILE_NAME in record["_error"]
    with pytest.raises(ValueError):
        parse_racecourseoffset_rows(index[:-1])
