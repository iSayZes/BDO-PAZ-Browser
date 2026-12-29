"""One synthetic chart per layout of clients 979 to 1985. Its frame events and element name the one layout that reads it."""

from __future__ import annotations

import struct

import pytest

from _paac.element_parameters import PARAMETERS_1366, PARAMETERS_1466, PARAMETERS_1474, ParameterTable
from _paac.layouts import (
    LAYOUT_1, LAYOUT_2, LAYOUT_3, LAYOUT_4, LAYOUT_5, LAYOUT_6, LAYOUT_7, LAYOUT_8, LAYOUT_9, LAYOUT_10,
    LAYOUT_11, LAYOUT_12, LAYOUT_13, LAYOUT_14, LAYOUT_15, LAYOUT_16, LAYOUT_17, LAYOUT_18, LAYOUT_19,
    LAYOUT_20, LAYOUT_21, LAYOUT_22, LAYOUTS, ChartLayout,
)
from _paac.parser import parse_chart
from _paac.records import chart_records

from .test_synthetic import _PARAMETER_VALUES, _chart, _event, _parameters

_ATTACK = struct.pack("<IIIIQ", 0, 0, 0, 0, 0)
_ARROW_SKILL = _ATTACK + bytes(4 * 7) + struct.pack("<QQ", 0, 0)
_EFFECT = struct.pack("<IIQ", 0, 0, 0)
_CATCH = _ATTACK + struct.pack("<II", 0, 0)
_CANNON_PREDICT = struct.pack("<III", 0, 0, 0) + b"\x01" * 36 + b"\x00"
_BLOCK = struct.pack("<Q", 2) + b"\x01\x02"
_LUA = struct.pack("<IIBB", 1, 2, 0, 0)

# Each layout with the frame events that tell it from its neighbours: (type, fields).
_CHARTS: tuple[tuple[ChartLayout, tuple[tuple[int, bytes], ...]], ...] = (
    (LAYOUT_1, ((0x9E, struct.pack("<I", 1)), (0x9F, bytes(28)))),
    (LAYOUT_2, ((0x9E, _ATTACK), (0x9F, bytes(29)), (0x07, _EFFECT + bytes(3 + 8)))),
    (LAYOUT_3, ((0x06, _EFFECT + bytes(3)),)),
    (LAYOUT_4, ((0x06, _EFFECT + bytes(3)),)),
    (LAYOUT_5, ((0x03, _ARROW_SKILL + b"\x01"), (0x06, _EFFECT + bytes(2)))),
    (LAYOUT_6, ((0x03, _ARROW_SKILL + b"\x01\x01"), (0x87, _CANNON_PREDICT))),
    (LAYOUT_7, ((0x04, _CATCH), (0xA7, _BLOCK))),
    (LAYOUT_8, ((0x04, _CATCH), (0xA7, struct.pack("<I", 0) + _BLOCK))),
    (LAYOUT_9, ((0x04, _CATCH + b"\x01"), (0x17, struct.pack("<I", 0)), (0x6F, _LUA))),
    (LAYOUT_10, ((0xAA, struct.pack("<I", 100)),)),
    (LAYOUT_11, ((0xAA, struct.pack("<IB", 100, 1)),)),
    (LAYOUT_12, ((0xAA, _BLOCK),)),
    (LAYOUT_13, ((0x17, struct.pack("<I", 0)),)),
    (LAYOUT_14, ((0x17, struct.pack("<IB", 0, 1)),)),
    (LAYOUT_15, ((0x9E, _ATTACK),)),
    (LAYOUT_16, ((0x9B, _ATTACK), (0x6F, _LUA))),
    (LAYOUT_17, ((0x9B, _ATTACK), (0x6F, _LUA))),
    (LAYOUT_18, ((0xAC, struct.pack("<I", 1)), (0x6F, struct.pack("<I", 0) + _LUA))),
    (LAYOUT_19, ((0xAC, struct.pack("<I", 1)),)),
    (LAYOUT_20, ((0x14, struct.pack("<I", 0)),)),
    (LAYOUT_21, ((0x14, struct.pack("<IHH", 0, 1, 7)), (0x30, _BLOCK))),
    (LAYOUT_22, ((0x14, struct.pack("<IHH", 0, 1, 7)), (0x30, b"\x01"))),
)
_EVENTS = {layout.number: events for layout, events in _CHARTS}


def _older_chart(layout: ChartLayout, table: ParameterTable) -> bytes:
    events = [_event(kind, fields, layout.event_base_size) for kind, fields in _EVENTS[layout.number]]
    row_a = struct.pack("<HHI", 3, 4, 5) if layout.action_row_a_u32 else struct.pack("<HH", 3, 4)
    return _chart(layout, parameters=_parameters(table), events=events, rows_a=(row_a,))


_CASES = [
    pytest.param(layout, table, id=f"layout{layout.number}-{table.size}")
    for layout, _ in _CHARTS
    for table in layout.parameters
]


@pytest.mark.parametrize(("layout", "table"), _CASES)
def test_each_older_layout_reads_its_own_chart(layout: ChartLayout, table: ParameterTable) -> None:
    chart = parse_chart(_older_chart(layout, table), "test.paac")
    assert (chart.layout, chart.events.count) == (layout.number, len(_EVENTS[layout.number]))
    [record] = chart_records(chart, [])
    assert record["action_name"] == "WAIT"
    assert record["unknown_fourth_rows"] == [[3, 4, 5 if layout.action_row_a_u32 else None]]
    assert {field: record[field] for field in _PARAMETER_VALUES} == _PARAMETER_VALUES


def test_an_element_without_the_values_at_0x34_has_none() -> None:
    [record] = chart_records(parse_chart(_older_chart(LAYOUT_14, PARAMETERS_1474), "test.paac"), [])
    assert (record["unknown_34"], record["unknown_str_refs_38"]) == (None, None)


def test_the_constant_byte_tells_the_two_323_byte_parameters_apart() -> None:
    assert not PARAMETERS_1466.fits(_parameters(PARAMETERS_1474))
    assert not PARAMETERS_1474.fits(_parameters(PARAMETERS_1466))


def test_parameters_no_layout_lists_do_not_read() -> None:
    parameters = _parameters(PARAMETERS_1366) + b"\x00"
    with pytest.raises(ValueError, match="284-byte element parameters"):
        parse_chart(_chart(LAYOUT_9, parameters=parameters), "test.paac")


@pytest.mark.parametrize(("size", "count_offset"), [(106, 0x67), (115, 0x70), (116, 0x70)])
def test_the_effect_parameter_size_places_the_attachment_count(size: int, count_offset: int) -> None:
    parameters = bytearray(size)
    parameters[count_offset] = 1
    effect = struct.pack("<IIQ", 0, 0, size) + bytes(parameters) + bytes(56)
    chart = parse_chart(_chart(LAYOUT_17, events=[_event(0x06, effect + bytes(2))]), "test.paac")
    assert chart.events.count == 1


def test_the_layouts_are_numbered_from_the_oldest() -> None:
    assert [layout.number for layout in LAYOUTS] == list(range(len(LAYOUTS), 0, -1))
