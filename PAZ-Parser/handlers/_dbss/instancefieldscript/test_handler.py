"""Checks on small built files: clients up to 3203 ship the table, the live client has none."""

from __future__ import annotations

import struct

import pytest

from bdo_models import PazEntry

from .handler import InstanceFieldScriptHandler, instance_field_script_offset_handler
from .parser import (
    FILE_NAME,
    LAYOUTS,
    OFFSET_FILE,
    ScriptLayout,
    parse_instancefieldscript_records,
    parse_instancefieldscriptoffset_rows,
)


_KNOWLEDGE_KEY = 9812
_STAGE_KEY = struct.Struct("<HHI")
_COUNT = struct.Struct("<I")


def _entry(name: str) -> PazEntry:
    return PazEntry("", f"gamecommondata/binary/{name}", 0, 0, 0, 0, 0)


def _text(value: str) -> bytes:
    return struct.pack("<Q", len(value)) + value.encode("utf-16-le")


def _stage(index: int, layout: ScriptLayout, is_not_open: int = 0) -> bytes:
    knowledge = (
        struct.pack("<QI", 1, _KNOWLEDGE_KEY + index)
        if layout.has_knowledge_list
        else struct.pack("<II", _KNOWLEDGE_KEY + index, 0)
    )
    end = struct.pack("<I", 0) if layout.has_end else b""
    head = _STAGE_KEY.pack(0, 2, index) + _text(f"Stage {index}") + _text("S") + struct.pack("<H", 5)
    return head + knowledge + struct.pack("<BBI", is_not_open, 0, 1) + end


def _file(layout: ScriptLayout) -> bytes:
    """Two fields: one with two stages, one with a closed stage."""
    first = _COUNT.pack(2) + _stage(0, layout) + _stage(1, layout)
    return _COUNT.pack(2) + first + _COUNT.pack(1) + _stage(2, layout, is_not_open=1)


def _offset_file(data: bytes, layout: ScriptLayout) -> bytes:
    size = len(_stage(0, layout))
    starts = (8, 8 + size, 8 + size * 2 + 4)
    assert starts[-1] + size == len(data)
    rows = [struct.pack("<III", index, start, size) for index, start in enumerate(starts)]
    key = struct.pack("<HH", 0, 2)
    return _COUNT.pack(2) + key + _COUNT.pack(2) + rows[0] + rows[1] + key + _COUNT.pack(1) + rows[2]


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout-{layout.number}")
def test_every_layout_reads_its_own_stages(layout: ScriptLayout) -> None:
    records = parse_instancefieldscript_records(_file(layout))
    assert [record["instance_field_type_index"] for record in records] == [0, 1, 2]
    assert [record["is_not_open"] for record in records] == [0, 0, 1]
    last = records[-1]
    assert (last["instance_mode"], last["instance_type"], last["need_life_point"]) == (0, 2, 5)
    assert last["need_coupon_for_enter"] == 1
    if layout.has_knowledge_list:
        assert last["need_knowledge_for_clear"] == [_KNOWLEDGE_KEY + 2]
        assert last["unknown_ui_simple_name_kr_02"] is None
    else:
        assert last["need_knowledge_for_clear"] is None
        assert last["unknown_ui_simple_name_kr_02"] == _KNOWLEDGE_KEY + 2


@pytest.mark.parametrize("layout", LAYOUTS, ids=lambda layout: f"layout-{layout.number}")
def test_offset_rows_point_at_their_stages(layout: ScriptLayout) -> None:
    data = _file(layout)
    rows = parse_instancefieldscriptoffset_rows(_offset_file(data, layout))
    for row in rows:
        key = (row["instance_mode"], row["instance_type"], row["instance_field_type_index"])
        assert _STAGE_KEY.unpack_from(data, row["data_offset"]) == key
    records = instance_field_script_offset_handler().get_records(_offset_file(data, layout), _entry(OFFSET_FILE), {})
    assert records == rows


def test_the_stage_table_shows_its_flags() -> None:
    handler = InstanceFieldScriptHandler()
    handler.lang = "en"
    records = handler.get_records(_file(LAYOUTS[0]), _entry(FILE_NAME), {})
    assert set(handler.sortable_fields()) <= records[0].keys()
    html = handler.render_records_page(records, 0, len(records))
    # The third stage is not open, and every stage allows direct entry.
    assert html.count("flag-no") == 1
    assert str(_KNOWLEDGE_KEY) in html


def test_a_truncated_file_raises() -> None:
    data = _file(LAYOUTS[0])
    (record,) = InstanceFieldScriptHandler().get_records(data[:-1], _entry(FILE_NAME), {})
    assert FILE_NAME in record["_error"]
    with pytest.raises(ValueError):
        parse_instancefieldscriptoffset_rows(_offset_file(data, LAYOUTS[0])[:-1])
