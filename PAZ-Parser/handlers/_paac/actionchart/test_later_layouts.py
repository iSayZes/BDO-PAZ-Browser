"""One synthetic chart per layout of clients 1991 to 3537. Its frame events and item lists name the one layout that reads it."""

from __future__ import annotations

import struct

import pytest

from _paac.element_parameters import PARAMETERS_2510, PARAMETERS_2513, ParameterTable
from _paac.layouts import (
    LAYOUT_23, LAYOUT_24, LAYOUT_25, LAYOUT_26, LAYOUT_27, LAYOUT_28, LAYOUT_29, LAYOUT_30, LAYOUT_31,
    LAYOUT_32, LAYOUT_33, LAYOUT_34, LAYOUT_35, LAYOUT_36, LAYOUT_37, LAYOUT_38, ChartLayout,
)
from _paac.parser import parse_chart
from _paac.records import chart_records

from .test_synthetic import _PARAMETER_VALUES, _chart, _event, _parameters

_BLOCK = struct.pack("<Q", 2) + b"\x01\x02"
_EFFECT = struct.pack("<IIQ", 0, 0, 0)
_CATCH = struct.pack("<IIIIQIIB", 0, 0, 0, 0, 0, 0, 0, 1)
_CATCH_LIVE = _CATCH + struct.pack("<H", 1)
_SOUND = struct.pack("<I", 0) + _BLOCK
_CASTING = struct.pack("<IIB", 1, 0, 0)
_ATTACK_BOUNDS = _BLOCK + bytes(33)
_MODEL_ANIMATION = struct.pack("<7I", 0, 0, 0, 0, 0, 0, 0)
_BATTLE_FX = bytes(12) + struct.pack("<I", 3)
_BATTLE_FX_LIVE = _BATTLE_FX + struct.pack("<f", 0.5)

# Each layout with the frame events that tell it from its neighbours: (type, fields).
_CHARTS: tuple[tuple[ChartLayout, tuple[tuple[int, bytes], ...]], ...] = (
    (LAYOUT_23, ((0xA1, _BATTLE_FX),)),
    (LAYOUT_24, ((0xA1, _BATTLE_FX_LIVE), (0xB4, b""))),
    (LAYOUT_25, ((0xA1, _BATTLE_FX_LIVE), (0xB4, b""))),
    (LAYOUT_26, ((0xA1, _BATTLE_FX_LIVE), (0xB4, bytes(8)))),
    (LAYOUT_27, ((0x86, _BLOCK),)),
    (LAYOUT_28, ((0x86, _BLOCK),)),
    (LAYOUT_29, ((0x86, _BLOCK),)),
    (LAYOUT_30, ((0x86, _BLOCK),)),
    (LAYOUT_31, ((0x86, _BLOCK), (0x8C, _MODEL_ANIMATION))),
    (LAYOUT_32, ((0x86, _BLOCK), (0x8C, _MODEL_ANIMATION + b"\x01"))),
    (LAYOUT_33, ((0x86, _ATTACK_BOUNDS), (0x06, _EFFECT + bytes(2)))),
    (LAYOUT_34, ((0x6C, struct.pack("<I", 1)), (0x06, _EFFECT + bytes(2)))),
    (LAYOUT_35, ((0x6C, _CASTING), (0x06, _EFFECT + bytes(2)))),
    (LAYOUT_36, ((0x06, _EFFECT + bytes(3)), (0x32, _BLOCK))),
    (LAYOUT_37, ((0x32, _SOUND), (0x04, _CATCH))),
    (LAYOUT_38, ((0x32, _SOUND), (0x04, _CATCH_LIVE), (0x14, struct.pack("<IHH", 0, 1, 7)))),
)
_CASES = [
    pytest.param(layout, events, table, id=f"layout{layout.number}-{table.size}")
    for layout, events in _CHARTS
    for table in layout.parameters
]


@pytest.mark.parametrize(("layout", "events", "table"), _CASES)
def test_each_later_layout_reads_its_own_chart(
    layout: ChartLayout, events: tuple[tuple[int, bytes], ...], table: ParameterTable
) -> None:
    data = _chart(layout, parameters=_parameters(table), events=[_event(kind, fields) for kind, fields in events])
    chart = parse_chart(data, "test.paac")
    assert (chart.layout, chart.events.count) == (layout.number, len(events))
    [record] = chart_records(chart, [])
    assert {field: record[field] for field in _PARAMETER_VALUES} == _PARAMETER_VALUES


def test_the_guard_type_moves_from_the_parameters_to_the_item_list() -> None:
    names = [{name for name, _, _ in table.fields} for table in (PARAMETERS_2510, PARAMETERS_2513)]
    assert ["guard_type" in fields for fields in names] == [True, False]
